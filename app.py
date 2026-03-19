# -*- coding: utf-8 -*-
"""
Created on Thu Mar 19 20:58:47 2026

@author: avdhe
"""
import streamlit as st
import ast

st.title("Code Debugging Assistant")

code = st.text_area("Enter Python Code:")

def check_syntax(code):
    try:
        ast.parse(code)
        return "No syntax errors found."
    except SyntaxError as e:
        return f"Line {e.lineno}: {e.msg}"

def auto_fix(code):
    lines = code.split("\n")
    fixed = []

    for line in lines:
        stripped = line.strip()

        if stripped.startswith(("if","for","while","def","else","elif")) and not stripped.endswith(":"):
            line += ":"

        if line.startswith(" ") and not line.startswith("    "):
            line = "    " + stripped

        fixed.append(line.rstrip())

    return "\n".join(fixed)

if st.button("Analyze Code"):
    st.write(check_syntax(code))

if st.button("Auto Fix Errors"):
    st.code(auto_fix(code), language="python")