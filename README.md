# Eval harness demo

Scores a mock model with canned replies and counts parse failures separately from wrong answers. The accuracy figures describe only these fixed replies.

BlogLLM article: <ARTICLE_LINK>

## Run

Python 3, standard library only. From this folder:

```sh
python3 demo.py
python3 test_demo.py
```

## Actual output

```text
<PASTE OUTPUT OF python3 demo.py>
```

## Sources

- Python `re` docs: https://docs.python.org/3/library/re.html


## Run output

```text
{'correct': 3, 'wrong': 1, 'parse_failure': 1}
accuracy over all cases:    3/5
accuracy over parsed cases: 3/4
```

![Demo output](screenshot.png)

Article: https://blogllm.com/p/misinterpreting-eval-harnesses-what-does-it-really-mean
