import streamlit as st
import ast

st.set_page_config(page_title="CodeInsight", layout="wide")
st.title("CodeInsight – Code Snippet Organizer & Explainer")

# ------------------- Code Input -------------------
code_input = st.text_area("Paste your Python code here:")

def explain_node(node):
    if isinstance(node, ast.FunctionDef):
        return f"Function `{node.name}` with {len(node.args.args)} argument(s)"
    elif isinstance(node, ast.ClassDef):
        return f"Class `{node.name}`"
    elif isinstance(node, ast.Assign):
        targets = [t.id for t in node.targets if isinstance(t, ast.Name)]
        return f"Variable(s) assigned: {', '.join(targets)}"
    elif isinstance(node, ast.Expr):
        if isinstance(node.value, ast.Call):
            func_name = getattr(node.value.func, 'id', getattr(node.value.func, 'attr', 'unknown'))
            return f"Function call: `{func_name}()`"
    elif isinstance(node, ast.If):
        return "If statement detected"
    elif isinstance(node, ast.For):
        return "For loop detected"
    elif isinstance(node, ast.While):
        return "While loop detected"
    return None

# ------------------- Explain Button -------------------
if st.button("Explain Code"):
    if not code_input.strip():
        st.warning("Please paste some code first!")
    else:
        try:
            tree = ast.parse(code_input)
            explanation = []

            for node in tree.body:
                desc = explain_node(node)
                if desc:
                    explanation.append(desc)

            if not explanation:
                explanation.append("Code detected but no functions, classes, variables, or common statements found.")

            st.subheader("Explanation:")
            for line in explanation:
                st.code(line)

        except Exception as e:
            st.error(f"Error parsing code: {e}")

# ------------------- Social Links -------------------
st.markdown("---")
st.subheader("Connect with Me")
linkedin_url = "https://www.linkedin.com/in/muhammad-usman-nasir-366bb6327/"
instagram_url = "https://https://www.instagram.com/voided.usman/"

st.markdown(f"[Connect on LinkedIn]({https://www.linkedin.com/in/muhammad-usman-nasir-366bb6327/})")
st.markdown(f"[Follow me on Instagram]({https://www.instagram.com/voided.usman/})")
