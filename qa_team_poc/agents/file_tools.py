import os
from google.adk.tools import FunctionTool

def read_file(file_path: str) -> str:
    """Reads the content of a file.
    
    Args:
        file_path: The path to the file to read.
        
    Returns:
        The content of the file, or an error message if the file cannot be read.
    """
    try:
        if not os.path.exists(file_path):
            return f"Error: File not found at {file_path}"
        
        with open(file_path, 'r') as f:
            return f.read()
    except Exception as e:
        return f"Error reading file: {str(e)}"

def list_files(directory_path: str = ".") -> str:
    """Lists files in a directory.
    
    Args:
        directory_path: The path to the directory to list. Defaults to current directory.
        
    Returns:
        A list of files in the directory, or an error message.
    """
    try:
        if not os.path.exists(directory_path):
            return f"Error: Directory not found at {directory_path}"
            
        files = os.listdir(directory_path)
        return "\n".join(files)
    except Exception as e:
        return f"Error listing files: {str(e)}"

read_file_tool = FunctionTool(func=read_file)
list_files_tool = FunctionTool(func=list_files)
