import json
import os
import re


def parse_and_group_monthly(
    input_file_path, output_dir=None, json_output_path=None
):
    """Parses Oliver's clean journal file and aggregates entries by Month (YYYY-MM)

    into clean Markdown files and a master JSON Knowledge Base.
    """
    # Use raw string path or resolve directory
    input_file_path = os.path.abspath(input_file_path)
    base_dir = os.path.dirname(input_file_path)

    if output_dir is None:
        output_dir = os.path.join(base_dir, "Oliver_Monthly_MD")

    if json_output_path is None:
        json_output_path = os.path.join(base_dir, "oliver_monthly_kb.json")

    # Check if input file exists
    if not os.path.exists(input_file_path):
        print(f"❌ Error: File not found at '{input_file_path}'")
        return

    print(f"📖 Opening file: {input_file_path}")
    os.makedirs(output_dir, exist_ok=True)

    with open(input_file_path, "r", encoding="utf-8", errors="ignore") as f:
        text = f.read()

    # Regex matching: ### [DD/MM/YYYY HH:MM] oliverhk or similar timestamp formats
    header_regex = r"### \[(\d{2}/\d{2}/\d{4})\s+\d{2}:\d{2}\]\s+\w+"
    parts = re.split(header_regex, text)

    # Group content by YYYY-MM
    monthly_data = {}

    for i in range(1, len(parts), 2):
        raw_date = parts[i]  # DD/MM/YYYY
        content_block = parts[i + 1].strip()

        day, month, year = raw_date.split("/")
        year_month_key = f"{year}-{month}"  # e.g., 2024-09

        if year_month_key not in monthly_data:
            monthly_data[year_month_key] = []

        formatted_entry = f"### [{raw_date}] oliverhk\n{content_block}"
        monthly_data[year_month_key].append(formatted_entry)

    print(
        f"📊 Successfully grouped records into {len(monthly_data)} Monthly Files.\n"
    )

    json_records = []

    for idx, (year_month, entries) in enumerate(
        sorted(monthly_data.items()), start=1
    ):
        full_month_text = "\n\n---\n\n".join(entries)

        # Detect tickers mentioned in this month
        raw_tickers = set(re.findall(r"\b[A-Z]{3,5}\b", full_month_text))
        ignore_words = {
            "THE",
            "AND",
            "FOR",
            "BUY",
            "SELL",
            "SHORT",
            "LONG",
            "DAILY",
            "CHART",
            "BEST",
            "WILL",
            "EASY",
            "NEWS",
            "GAIN",
            "PULL",
            "HIGH",
            "LOW",
            "THIS",
            "THAT",
            "WITH",
            "FROM",
            "HAVE",
            "WHAT",
            "SOME",
            "MAKE",
        }
        detected_tickers = sorted(list(raw_tickers - ignore_words))

        # Save Monthly Markdown File
        md_filename = f"Oliver_Review_{year_month}.md"
        md_filepath = os.path.join(output_dir, md_filename)

        header_block = f"""---
Year_Month: {year_month}
Total_Entries: {len(entries)}
Detected_Tickers: {detected_tickers[:15]}
---

# Oliver Trade Reviews & Journal — {year_month}

"""
        with open(md_filepath, "w", encoding="utf-8") as md_file:
            md_file.write(header_block + full_month_text)

        word_count = len(full_month_text.split())
        est_tokens = int(word_count * 1.3)

        # Build JSON Record
        json_records.append(
            {
                "month_id": f"month_{idx:02d}",
                "year_month": year_month,
                "total_entries": len(entries),
                "word_count": word_count,
                "estimated_tokens": est_tokens,
                "tickers": detected_tickers,
                "content": full_month_text,
            }
        )

        print(
            f"  ✅ [{idx:02d}/{len(monthly_data)}] Saved: {md_filename} | Entries: {len(entries)} | Tokens: ~{est_tokens:,}"
        )

    # Export Master Monthly JSON
    with open(json_output_path, "w", encoding="utf-8") as jf:
        json.dump(json_records, jf, indent=2, ensure_ascii=False)

    print(f"\n🎉 Extraction Complete!")
    print(f"  • Monthly Markdown Folder: {output_dir}")
    print(f"  • Master JSON KB File:     {json_output_path}")


if __name__ == "__main__":
    # Your exact file path
    INPUT_FILE = r"C:\Users\Chanelwyn\Documents\Oliver Discord Achive\Oliver_Review_CLEAN.txt"

    parse_and_group_monthly(INPUT_FILE)