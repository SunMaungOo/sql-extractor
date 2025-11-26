from extract import remove_sql_comment,extract_view,extract_procedure_code
from typing import Optional
import sys


def show_help():
    print("Usage:")
    print(f"python {__file__} [options] [sql_text]\n")
    print("Description:")
    print("  This script extract SQL text from object definitions. You can extract specific parts of the SQL text based on the provided options.")
    print("  If no options are provided, the script will attempt to extract both view and stored procedure definitions from the SQL text.\n")
    print("Options:")
    print("  -h, --help     Show this help message and exit.")
    print("  -v, --view     Extract the SQL text from view code.")
    print("  -p, --proc     Extract the SQL text from stored procedure code.\n")
    print("Arguments:")
    print("  sql_text       The SQL text from which object definitions will be removed.\n")
    print("Without options:")
    print("  If no options are provided, the script will attempt to remove both view and stored procedure code from the SQL text.")

def process_sql(sql:str,option:Optional[str])->Optional[str]:

    clean_sql = remove_sql_comment(sql)

    output_sql = None

    if option=="-v" or option=="--view":
        output_sql = extract_view(clean_sql)

    elif option=="-p" or option=="--proc":
        output_sql = extract_procedure_code(clean_sql)
        
    else:
        output_sql = extract_view(clean_sql)

        if output_sql is None:
            output_sql = extract_procedure_code(clean_sql)
    
    return output_sql 

def main(argv)->int:

    processed_sql = None

    if len(argv)<1:
        show_help()

        return 1
    
    elif len(argv)==1:

        if argv[0]=="-h" or argv[0]=="--help":
            show_help()
            return 1
        
        processed_sql = process_sql(sql=argv[0],option=None)

    elif len(argv)==2:
        processed_sql = process_sql(sql=argv[1],option=argv[0])

    else:
        show_help()

        return 1
    
    if processed_sql is None:
        return 1
    
    print(processed_sql)

    return 0

if __name__=="__main__":
    sys.exit(main(sys.argv[1:]))