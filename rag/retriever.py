def retrieve_clauses(vectorstore, claim_text, k=4):
    """
    Retrieves top-k relevant policy clauses for a given claim.
    
    Args:
        vectorstore: FAISS vector store instance
        claim_text (str): User claim description
        k (int): Number of clauses to retrieve
    
    Returns:
        List[str]: Retrieved clause texts
    """

    # Create retriever
    retriever = vectorstore.as_retriever(
        search_kwargs={"k": k}
    )

    # NEW LangChain API (correct method)
    docs = retriever.invoke(claim_text)

    # Extract text content
    clauses = [doc.page_content for doc in docs]

    return clauses