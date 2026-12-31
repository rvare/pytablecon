import csv
import pytable_constants as ptc

def mdtable_to_csv(file_name: str) -> None:
    """
    Converts a Markdown to CSV.

    Keyword arguements:
    file_name: contains the path of the file that is to be converted.
    """
    # Get Markdown table
    md_lines: list[str] = []
    with open(file_name, encoding="utf-8") as md_file:
        for i in md_file:
            md_lines.append(i)

    # Process Markdown table and convert
    processed_lines: list[str] = [x.strip('\n').split('|') for x in md_lines]
    del processed_lines[1] # Deletes Markdown alignment columns.

    str_lines: list[str] = []
    for i in processed_lines:
        if i[0] == '' and i[-1] == '':
            del i[0]
            del i[-1]
        # Remove white spaces in string
        for j, s in enumerate(i):
            i[j] = s.strip()
        str_lines.append(i)
    
    # Output to file
    output_path: str = file_name.replace(ptc.MARKDOWN_FILE_EXTENSION, ptc.CSV_FILE_EXTENSION)
    with open(output_path, mode="w", newline="", encoding="utf-8") as output_file:
        writer = csv.writer(output_file)
        writer.writerows(str_lines)

def tsv_to_csv(file_name: str) -> None:
    """
    Converts a TSV file to a CSV file.

    Keyword arguements:
    file_name: contains the path of the file that is to be converted.
    """
    with open(file_name, encoding="utf-8", newline="") as tsv_file:
        # TSV input uses literal quotes, not CSV-style quoting.
        reader = csv.reader(tsv_file, delimiter="\t", quoting=csv.QUOTE_NONE)
        rows = list(reader)

    output_path = file_name.rsplit(".", 1)[0] + "." + ptc.CSV_FILE_EXTENSION
    with open(output_path, "w", encoding="utf-8", newline="") as output_file:
        writer = csv.writer(output_file, lineterminator="\n")
        writer.writerows(rows)
