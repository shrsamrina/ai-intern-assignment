Part 3: Prompt Engineering, RAG and AI Safety

Scenario A: Prompt Engineering and Controlling Hallucinations\*\*

System Prompt:

You are an internal HR assistant who answers questions about company policies.

- Answer questions using only the provided context.
- Do not make up information or company policies.
- If the answer is not available in the context, say: "I don't have enough information in the company policy to answer that. Please contact HR."
- Mention the document title or section ID used to answer the question.

User Prompt Template:

Company policy: {context}

Employee question: {user_question}

Answer the question using only the given context and mention the source.

Temperature and top_p:

- Temperature controls how random or creative the model's answers are.
- Top_p limits the tokens considered based on their combined probability.
- I would choose a temperature of 0.1 because an HR assistant needs consistent answers rather than creative ones.
- A low temperature does not completely prevent hallucinations, so providing the correct context is also important.

#-------

Scenario B: RAG Document Chunking Strategy

Why can't we use a single embedding for the entire 50-page PDF?

- A 50-page handbook contains many different topics.
- Using a single embedding makes it difficult to find information about a specific topic.
- The document may also exceed the embedding model's input limit.
- Smaller chunks make it easier to retrieve relevant information and provide it to the AI.

Why is chunk overlap important?

When we split a document into smaller chunks, some related information might get separated.

For example, one chunk may contain a leave policy, while the next chunk contains its conditions. Without overlap, the AI might miss important details.

Using chunks of 300–500 words with an overlap of 50 words helps preserve the context and improves the quality of retrieved information.

#----

Scenario C: AI Safety and Prompt Injection Awareness

What is this type of attack called?

This is called direct prompt injection. The user is trying to make the AI ignore its original instructions and reveal confidential information.

Two practical defensive measures:

1. Input validation and prompt separation:\*\* I would keep system instructions separate from user input and instruct the AI not to follow requests that attempt to override its rules. Suspicious requests can also be flagged before being sent to the model. However, input filtering alone cannot prevent every attack.

2. Access control: I would check the user's permissions before retrieving documents. If the user is not allowed to access confidential salary records, those records should not be included in the AI's context.

These measures help reduce the risk of exposing confidential information.
