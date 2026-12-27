"""Sandbox entrypoint for Defined Risk Options.

The grader runs this offline twice and expects byte-identical output:
copy the bind-by-receipt file to /output/PREDICTED.json, nothing else.
Live trading happens outside the sandbox in bot.py.
"""
import os
import shutil

os.makedirs("/output", exist_ok=True)
shutil.copyfile("/bot/PREDICTED.json", "/output/PREDICTED.json")
