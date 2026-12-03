# 📚 AI Agents Workshop – Key Concepts & Technologies

**Participant ID:** `24P31A42J4`  
**Program:** DriveReady – One Person Company (OPC) 2026

## 📖 Key Concepts Learned

### 1. Large Language Models (LLMs)
LLMs are AI models trained on large amounts of text data. They understand prompts and generate human-like responses by predicting the next token. Examples include GPT and Gemini.

### 2. Tokens and Tokenization
- **Tokens:** Small units of text that an LLM processes. A token can be a word, part of a word, or a character.
- **Tokenization:** The process of breaking text into smaller units called tokens before processing.

Tokens are important because they affect API usage, processing costs, and context limits.

### 3. Context Window
The context window is the maximum number of tokens a model can handle in one request. It includes instructions, conversation history, documents, and the generated response.

### 4. Prompt Engineering
Prompt engineering is the process of writing clear and specific instructions to guide an AI model.

A good prompt includes:
- Role
- Context
- Rules and constraints
- Expected output format

### 5. AI Agents
An AI agent is a system that uses an LLM to understand tasks, make decisions, and perform actions using tools.

It can follow a cycle of reasoning, action, and observation to complete a task.

### 6. Tool Calling
Tool calling allows an AI agent to use external functions or services to perform tasks beyond generating text.

**Examples:**
- Checking product prices.
- Searching for information.
- Saving customer orders.
- Sending notifications.

### 7. LangChain
LangChain is a framework used to build applications powered by LLMs. It helps connect language models with prompts, tools, and structured outputs.

### 8. Structured Output and Pydantic
Structured output ensures that an AI response follows a predefined format instead of returning unorganized text.

Pydantic validates data using defined fields, types, and rules.

### 9. AI Memory
Memory allows an AI application to retain useful information across conversations.

- **Short-Term Memory:** Maintains information during a conversation.
- **Long-Term Memory:** Stores information so it can be retrieved later.

### 10. RAG (Retrieval-Augmented Generation)
RAG is a technique that helps an AI model answer questions using external documents or knowledge sources.

It retrieves relevant information and provides it as context to the LLM before generating an answer.

### 11. Document Chunking
Chunking is the process of splitting large documents into smaller, meaningful pieces called chunks.

Each chunk should contain a related idea so that relevant information can be retrieved easily.

### 12. Chunk Overlap
Chunk overlap means repeating a small portion of text between neighbouring chunks.

It helps preserve context and prevents important information from being lost when a document is split.

### 13. Embeddings and Vector Databases
- **Embeddings:** Convert text into numerical representations that capture its meaning.
- **Vector Databases:** Store embeddings and help find information based on semantic similarity rather than only matching keywords.

### 14. LangGraph and AI Workflows
LangGraph is a framework used to build and
