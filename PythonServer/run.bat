@echo off

for %%F in ("LlamaModel\*.llamafile") do (
    start cmd /k "%%F"
)
start cmd /k uvicorn main:app --reload --host 0.0.0.0 --port 8000