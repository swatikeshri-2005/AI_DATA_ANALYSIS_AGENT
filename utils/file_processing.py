import pandas as pd # type: ignore

def load_file(file):

  
    file_name = file.name
    
    if file_name.endswith(".csv"):
        df = pd.read_csv(file)

  
    elif file_name.endswith(".xlsx"):
        df = pd.read_excel(file)

    else:
        raise ValueError("Unsupported file type")

    return df