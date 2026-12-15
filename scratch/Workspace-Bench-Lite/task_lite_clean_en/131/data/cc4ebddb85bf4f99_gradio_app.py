import gradio as gr
import pandas as pd
import atexit 
import os
import json
from pathlib import Path
import shutil
import re
import glob
import pickle
import io
import sys

from tqdm import tqdm
from loguru import logger

from query.primitive_pipeline import *
from table2tree.extract_excel import *
from table2tree.feature_tree import *
from utils.constants import DELIMITER

def answer_question(
    qa_pair: dict,                          # A single QA pair
    table_file: str,                        # Original table file path
    cache_dir: str,                           # Path for storing HO-Tree intermediate results
    enable_query_decompose: bool = True,    # Whether to enable query decomposition
    enable_emebdding: bool = True,          # Whether to enable the embedding mechanism
    log_dir: str = LOG_DIR                  # Log directory
):
    
    query = qa_pair["query"]

    ##### Create a log file named table_id_question_id.log
    log_file = os.path.join(log_dir, f'temp.log')
    log_file_handler = logger.add(log_file)

    logger.info(f"{DELIMITER} Start answering the question {DELIMITER}")

    start_time = time.time()

    logger.info(f"Question ID: temp")
    logger.info(f"Table ID: temp")
    logger.info(f"Question: {query}")

    ##### Load the HO-Tree
    pkl_file = os.path.join(cache_dir, f'temp.pkl')
    embedding_cache_file = os.path.join(cache_dir, f'temp.embedding.json')
    with open(pkl_file, 'rb') as file:
        ho_tree = pickle.load(file)

    logger.info(f"Loading PKL File: {pkl_file}")
    logger.info(f"Loading Embedding Cache File: {embedding_cache_file}")

    final_answer, _, reliability = qa_RWP(
        query=query,
        ho_tree=ho_tree,
        table_file=table_file,
        embedding_cache_file=embedding_cache_file,
        enable_emebdding=enable_emebdding,
        enable_query_decompose=enable_query_decompose,
    )
    qa_pair["reliability"] = reliability
    qa_pair["model_output"] = final_answer

    end_time = time.time()

    logger.info(f"{DELIMITER} Question answered successfully! {DELIMITER}")
    logger.info(f"Cost time: {end_time - start_time}")
    
    logger.remove(log_file_handler)
    
    return qa_pair

def process_table_for_tree(file):
    """Process the table and generate the H-OTree structure."""
    if file is None:
        return "Please select a table file first", ""
    clear_all()        
    try:
        cache_dir = "cache"
        log_dir = "log"
        os.makedirs(cache_dir, exist_ok=True)
        source_filename = os.path.splitext(os.path.basename(file.name))[0]
                
        # Create a temporary file
        temp_dir = "data/SSTQA/temp_tables"
        os.makedirs(temp_dir, exist_ok=True)
        temp_file = os.path.join(temp_dir, "temp.xlsx")
        shutil.copy2(file.name, temp_file)
                
        # Read the table
        df = pd.read_excel(temp_file)
            
        f_tree = get_excel_feature_tree(temp_file, log_dir=log_dir, vlm_cache=False)
        tree_json = f_tree.__json__()
        tree_str = f_tree.__str__([1])
                
        # Save intermediate files
        with open(os.path.join(cache_dir, f"temp.pkl"), "wb") as f:
            pickle.dump(f_tree, f)
        with open(os.path.join(cache_dir, f"temp.txt"), "w", encoding='utf-8') as f:
            f.write(tree_str)
        with open(os.path.join(cache_dir, f"temp.json"), "w", encoding='utf-8') as f:
            json.dump(tree_json, f, indent=4, ensure_ascii=False)
                
                # Generate embedding vectors
        embedding_dict = EmbeddingModel().get_embedding_dict(f_tree.all_value_list())
        EmbeddingModel().save_embedding_dict(
            embedding_dict, os.path.join(cache_dir, f"temp.embedding.json")
        )
        gr.Info("✅ Table parsing completed! The H-OTree structure has been generated.")
        return tree_json
         
    except Exception as e:
        import traceback
        error_msg = f"Processing error: {str(e)}\nError details: {traceback.format_exc()}"
        gr.Warning(f"❌ Failed to generate tree: {error_msg}")
        return None
    
        
def process_question_only(question):
    """Process the question only and return the answer."""
    table_file = "data/SSTQA/temp_tables/temp.xlsx"
    if not os.path.exists(table_file):
        gr.Warning("Please upload a table first")
        return "Please upload a table first"
    if not question.strip():
        gr.Warning("Please enter a question")
        return "Please enter a question"
    try:
        qa_pair = {
           "id": "temp",
           "table_id": "temp",
        "query": question.strip()
        }
        cache_dir = "cache"
        result=answer_question(
           qa_pair=qa_pair,
           table_file=table_file,
           cache_dir=cache_dir,
           enable_emebdding=True,
           enable_query_decompose=True,
           log_dir="log"
        )
        if result :
            gr.Info("✅ Answer generated successfully!")
            return f"Answer: {result.get('model_output', 'No answer')}\n\nReliability: {result.get('reliability', 'Unknown')}"
        else:
            gr.Warning("❌ Failed to generate the answer")
            return "Failed to generate the answer"
    except Exception as e:
        import traceback
        error_msg = f"Processing error: {str(e)}\nError details: {traceback.format_exc()}"
        gr.Warning(f"❌ Failed to generate the answer: {error_msg}")
        return "Failed to generate the answer"

def clear_all():
    """Clear all content and delete related files."""
    import shutil
    import os    
    # Delete temporary table files
    temp_dir = "data/SSTQA/temp_tables"
    if os.path.exists(temp_dir):
        shutil.rmtree(temp_dir)
        os.makedirs(temp_dir, exist_ok=True)  # Recreate an empty directory
    
    # Delete all files in the log directory
    log_dir = "log"
    if os.path.exists(log_dir):
        for file in os.listdir(log_dir):
            file_path = os.path.join(log_dir, file)
            if os.path.isfile(file_path):
                os.remove(file_path)

    # Delete all files in the cache directory
    cache_dir = "cache"
    if os.path.exists(cache_dir):
        for item in os.listdir(cache_dir):
            item_path = os.path.join(cache_dir, item)
            if os.path.isfile(item_path):
                os.remove(item_path)
            elif os.path.isdir(item_path):
                shutil.rmtree(item_path)  # Recursively delete subdirectories
    
    return None, "", "", {}  # Clear all UI components
def create_interface():
    with gr.Blocks(
        title="ST-Raptor Table Question Answering System",
        theme=gr.themes.Soft(),
        css="""
        .container { max-width: 1200px; margin: 0 auto; }
        .header { text-align: center; padding: 20px; }
        .input-section { background: #f8f9fa; padding: 20px; border-radius: 10px; }
        .output-section { background: white; padding: 20px; border-radius: 10px; margin-top: 20px; }
        .H-OTree-output {
            height:600px !important;
            max-height: 600px !important;
            overflow-y: hidden !important;
            font-size: 13px;
            padding:10px;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
        }
        .H-OTree-output .json-container {
            max-height: 580px !important;
            overflow-y: auto !important;
        }
        .question-output {
            max-height: 300px !important;
            overflow-y: auto !important;
        }
        """
    ) as demo:
        
        gr.Markdown("""
        <div class="header">
            <h1>📊 ST-Raptor Table Question Answering System</h1>
            <p>Upload an Excel table and ask questions in natural language to get intelligent answers.</p>
        </div>
        """)
        
        # Top area: compact input section with upload and clear buttons
        with gr.Row():
            table_input = gr.File(
                label="Upload Excel Table",
                file_types=[".xlsx", ".xls"],
                height=150,
                scale=3
            )
            with gr.Column(scale=1):
               upload_btn = gr.Button("📤 Upload", variant="primary")
               
               clear_top_btn = gr.Button("🗑️ Clear", variant="secondary")
        
        # Main content area: two-column layout
        with gr.Row():
            # Left side: H-OTree JSON output panel
            with gr.Column(scale=1):
                gr.Markdown("### 📁 H-OTree Structure")
                tree_output = gr.JSON(
                    label="H-OTree JSON",
                    elem_classes="H-OTree-output"
                )
            
            # Right side: question submission area
            with gr.Column(scale=1):
                # Question input box
                gr.Markdown("### ❓ Submit a Question")
                question_input = gr.Textbox(
                    label="Enter your question",
                    lines=3,
                    placeholder="For example: What is the total sales amount? Which product has the highest sales volume?",
                    show_copy_button=True
                )
                
                # Submit question button
                submit_question_btn = gr.Button(
                    "🚀 Submit Question", 
                    variant="primary",
                    size="lg"
                )
                
                # Question output box
                gr.Markdown("### 💬 Answer")
                answer_output = gr.Textbox(
                    label="AI Answer",
                    lines=8,
                    show_copy_button=True,
                    placeholder="The AI answer will appear here...",
                    interactive=False,
                    elem_classes="question-output"
                )
        
        # Example questions
        gr.Markdown("### 💡 Example Questions")
        examples = gr.Examples(
            examples=[
                ["What is the total sales amount?"],
                ["Which product has the highest sales volume?"],
                ["How many rows and columns does the table have?"]
            ],
            inputs=[question_input],
            label="Click an example to try quickly"
        )
        
        # Upload button click event: process the table and generate the H-OTree
        upload_btn.click(
            fn=process_table_for_tree,
            inputs=[table_input],
            outputs=[tree_output]
        )
        
        # Submit question button click event - process the question
        submit_question_btn.click(
            fn=process_question_only,
            inputs=[question_input],
            outputs=[answer_output]
        )
        
        # Clear button click event
        clear_top_btn.click(
            fn=clear_all,
            inputs=[],
            outputs=[table_input, question_input, answer_output, tree_output]
        )
    
    return demo

def main():
    print("🚀 Launching the ST-Raptor Gradio interface...")
    print("📋 Access URL: http://localhost:7860")
    print("⏹️  Press Ctrl+C to stop the service")
    
    def cleanup():
        clear_all()
    def signal_handler(signum, frame):
        print("🛑 Service stopped. Cleaning cache...")
        cleanup()
        sys.exit(0)
    import signal
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    atexit.register(cleanup)
    
    demo = create_interface()
    demo.close(cleanup)
    try:
        demo.launch(
           server_name="0.0.0.0",  # Allow external access
           server_port=7860,       
           share=False,            # Do not generate a public link
           debug=True,             
           show_error=True        
        )
    except KeyboardInterrupt:
        print("🛑 Service stopped. Cleaning cache...")
        cleanup()
    finally:
        cleanup()

if __name__ == "__main__":
    main()