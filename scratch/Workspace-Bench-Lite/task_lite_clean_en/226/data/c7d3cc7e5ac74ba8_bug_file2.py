def load_medical_data():
    medical_data = {
        "Medical Electronic Thermometer": {
            "classification_level": "Class I",
            "regulatory_requirements": "1. No business license is required. The product can be produced and sold after filing is completed; 2. The manufacturer must have corresponding production conditions; 3. The product must comply with national standard GB/T 21417.1-2008 'Medical Electronic Thermometer Part 1: Basic Requirements'."
        },
        "Electronic Blood Pressure Monitor (Cuff Type)": {
            "classification_level": "Class II",
            "regulatory_requirements": "1. A product registration certificate is required before production and sale; 2. The business entity must obtain the filing certificate for Class II medical device operation; 3. The product must comply with industry standard YY 0670-2008 'Electronic Blood Pressure Monitor'; 4. Regular metrological calibration is required to ensure measurement accuracy."
        },
        "Disposable Sterile Syringe (with Needle)": {
            "classification_level": "Class III",
            "regulatory_requirements": "1. A product registration certificate is required before production, with registration inspection reports submitted; 2. The business entity must obtain a Class III Medical Device Operation License; 3. The production process must comply with the GMP requirements for medical device manufacturing; 4. The product is for single use only and must be destroyed as medical waste after use. Reuse is prohibited."
        }
    }
    return medical_data


def fuzzy_search_medical(device_name, medical_data):
    keyword = device_name.strip().lower()
    matching_results = []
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
