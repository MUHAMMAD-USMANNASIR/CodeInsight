import streamlit as st
import ast
import textwrap

# Title
st.title("Code Snippet Organizer & Explainer")

# Input code
code_input = st.text_area("Paste your code here:")

if st.button("Explain Code"):
    if not code_input.strip():
        st.warning("Please paste some code first!")
    else:
        try:
            # Try parsing the code to check syntax
            tree = ast.parse(code_input)
            explanation = "This code defines the following:\n\n"

            for node in tree.body:
                if isinstance(node, ast.FunctionDef):
                    explanation += f"- Function: {node.name} with {len(node.args.args)} argument(s)\n"
                elif isinstance(node, ast.ClassDef):
                    explanation += f"- Class: {node.name}\n"
                elif isinstance(node, ast.Assign):
                    targets = [t.id for t in node.targets if isinstance(t, ast.Name)]
                    explanation += f"- Variable(s) assigned: {', '.join(targets)}\n"

            if explanation.strip() == "This code defines the following:":
                explanation += "- Basic code structure detected (no functions, classes, or direct assignments)."

            st.subheader("Explanation:")
            st.code(textwrap.dedent(explanation))
        except Exception as e:
            st.error(f"Error parsing code: {e}")
