import streamlit as st
from guards import check_message
from rag import search_knowledge_base

st.set_page_config(
    page_title="Airtel Care Assistant",
    page_icon="📱"
)

st.title("Airtel Care and Retention Assistant")
st.write("A basic customer-care knowledge-base demo.")

question = st.text_area("Enter a customer question")

if st.button("Search"):
    safety = check_message(question)

    if not safety["allowed"]:
        st.warning(safety["reason"])
    else:
        results = search_knowledge_base(question)

        if results:
            st.subheader("Knowledge-base results")

            for result in results:
                st.write(result["article"])
        else:
            st.info("No matching knowledge-base article was found.")

st.caption("Demonstration only. This is not a live Airtel support service.")