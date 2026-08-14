pip install uv

uv init .   

Uv add fastmcp

Fastmcp version

# to test server at mcp inspector
uv run fastmcp inspect main.py  

# to run
uv run fastmcp run main.py 

# add the server to claude desktop
uv run fastmcp install claude-desktop main.py 

# to get path of uv to paste this path for instead of uv
(.venv) PS C:\Expense tracker> where.exe uv
Example path - C:\Users\sambh\AppData\Local\com.LangflowDesktop\uv\uv.exe 
