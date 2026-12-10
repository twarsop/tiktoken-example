# tiktoken-example

This repo contains a simple Python script demonstrating how input text is tokenised for input into AI models. Specifically using the [OpenAI tiktoken](https://github.com/openai/tiktoken) tokeniser library.

If you want to see more information about model tokenisation I've written a blog post discussing it [here](https://tomwarsop.dev/blog/2026-12-10-what-are-ai-model-tokens.html).

## First Time Setup and Execution Instructions

You can run the Python script in this example within a virtual environment so you don't have to install the `tiktoken` library globally.

- Clone the repo
- Move into the repo folder: `cd tiktoken-example`
- Setup a local Python virtual environment: `python3 -m venv .venv`
- Activate the environment: `source .venv/bin/activate`
- Install the required libraries (already part of this repo): `pip install -r requirements.txt`
- Run the script: `python3 tiktoken_example.py`
- Once done deactivate the local environment: `deactivate`

## Subsequent Execution Instructions

After the initial virtual environment setup you will only need to: activate the virtual environment, run the script, deactivate the virtual environment:

- Activate the environment: `source .venv/bin/activate`
- Run the script: `python3 tiktoken_example.py`
- Once done deactivate the local environment: `deactivate`

## Example Executions

```
Enter some text: hello world
Token IDs: [24912, 2375]
Token count: 2
   24912 -> 'hello'
    2375 -> ' world'
Decoded: hello world
```

```
Enter some text: hello,world
Token IDs: [24912, 11, 24169]
Token count: 3
   24912 -> 'hello'
      11 -> ','
   24169 -> 'world'
Decoded: hello,world
```

```
Enter some text: helloworld
Token IDs: [10844, 192256]
Token count: 2
   10844 -> 'hell'
  192256 -> 'oworld'
Decoded: helloworld
```

```
Enter some text: thisisamadeupword
Token IDs: [851, 276, 313, 973, 817, 1801]
Token count: 6
     851 -> 'this'
     276 -> 'is'
     313 -> 'am'
     973 -> 'ade'
     817 -> 'up'
    1801 -> 'word'
Decoded: thisisamadeupword
```
Notice that the tokens don't always follow the expected words boundaries.