# Project: Wikipedia QA-Chatbot

![alt](../../static/chatbot.jpg)

## Description
In this project you should implement a chatbot which is able to answer questions based on information from Wikipedia. You can do this either in a notebook or in a small streamlit app.

## Your Job
Implement a chatbot which can answer questions based on information from wikipedia. You can use any chatbot you like: open-source, GPT, Claude, Gemini, ... However you are not allowed to use wrappers like langchain or llama-index!

Ideally the chatbot should be multi-turn-able. If this is too hard you can also implement a chatbot which just answers individual questions without chat-history.

## Tips and Tricks

One could do this in various ways. Here are at least two:

* Build a RAG Application based on a static dump of wikipedia (for example using this [dataset](https://huggingface.co/datasets/wikimedia/wikipedia))
* Asking the chatbot first which wikipedia articles it wants to read and then use the [Wikipedia API](https://wikipedia-api.readthedocs.io/en/latest/README.html) to pull the relevant articles into the chatbots context