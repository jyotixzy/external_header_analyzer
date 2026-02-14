from analyzer.subject_analyzer import analyze_subject

if __name__ == "__main__":
    subject = input("Enter Subject: ")

    result = analyze_subject(subject)

    print("\n=== RESULT ===")
    for k, v in result.items():
        print(f"{k}: {v}")
