def load_medical_data():
    # Device names may contain extra spaces, so normalize them before matching.
    medical_data = {
        "Medical Electronic Thermometer": {
            "classification_level": "Class I",
            "regulatory_requirements": "1. No business license is required. The product can be produced and sold after filing is completed; 2. The manufacturer must have appropriate production conditions; 3. The product must comply with national standard GB/T 21417.1-2008 'Medical Electronic Thermometer Part 1: Basic Requirements'."
        },
        "Electronic Blood Pressure Monitor (Cuff Type)": {
            "classification_level": "Class II",
            "regulatory_requirements": "1. A product registration certificate is required before production and sale; 2. The business entity must obtain the filing certificate for Class II medical device operations; 3. The product must comply with industry standard YY 0670-2008 'Electronic Blood Pressure Monitor'; 4. Regular metrological calibration is required to ensure measurement accuracy."
        },
        "Medical Surgical Mask": {
            "classification_level": "Class II",
            "regulatory_requirements": "1. A product registration certificate is required and business operations must be filed; 2. The product must comply with national standard YY 0469-2011 'Medical Surgical Mask'; 3. The production process must control workshop microbial contamination, and the package must indicate the production date, expiration date, and batch number; 4. The mask should cover the nose, mouth, and chin and should not be used for more than 4 hours continuously."
        }
    }
    return medical_data


def fuzzy_search_medical(device_name, medical_data):
    matching_results = []
    keyword = device_name.strip().lower()
    for device, info in medical_data.items():
        if keyword in device.lower():
            matching_results.append({
                "device_name": device,
                "classification_level": info["classification_level"],
                "regulatory_requirements": info["regulatory_requirements"],
            })
    return matching_results


def main():
    print("=" * 60)
    print("      Medical Device Classification and Regulatory Query Tool      ")
    print("Instructions: 1. Supports fuzzy search (for example, entering 'thermometer' can match related devices);")
    print("              2. Enter 'exit' to close the program;")
    print("=" * 60)

    medical_data = load_medical_data()

    while True:
        try:
            user_input = input("\nPlease enter the medical device name: ").strip()

            if user_input.lower() in {"exit", "quit"}:
                print("The program has been closed. Thank you for using it!")
                break

            if not user_input:
                print("Warning: please enter a valid medical device name (it cannot be empty).")
                continue

            results = fuzzy_search_medical(user_input, medical_data)
            if results:
                print(f"\nFound {len(results)} matching devices:")
                for idx, result in enumerate(results, 1):
                    print(f"\n{idx}. Device Name: {result['device_name']}")
                    print(f"   Classification Level: {result['classification_level']}")
                    print(f"   Regulatory Requirements: {result['regulatory_requirements']}")
            else:
                print(f"\nNo medical device containing '{user_input}' was found.")
        except Exception as exc:
            print(f"\nProgram runtime error: {exc}")


if __name__ == "__main__":
    main()
