# Importing questions from CSV

In the app, choose **Question Bank > Import questions from CSV** and enter
the path of the file. Try it with `data/sample_import.csv`.

| Column | Required | Value |
|---|---|---|
| `type` | Yes | `mcq`, `true_false` or `short_answer` |
| `text` | Yes | The question |
| `topic` | Yes | For example `Testing` |
| `answer` | Yes | MCQ: a letter such as `B`. True/False: `True` or `False`. Short answer: accepted answers separated by `\|` |
| `options` | MCQ only | Options separated by `\|` |
| `subject` | No | `General` if empty |
| `difficulty` | No | `easy`, `medium` (default) or `hard` |
| `explanation` | No | Shown after answering |
| `tags` | No | Separated by `\|` |

Put double quotes around any text that contains a comma. Rows with mistakes
and repeated questions are skipped and listed with their line numbers.

## Making a CSV from slides or a PDF

Give your slides to an AI assistant with this prompt:

```text
Make 20 exam questions from the attached slides. Use only facts from the
slides. Reply with only CSV in a code block, using exactly this header:
type,subject,topic,text,options,answer,difficulty,explanation,tags

Rules:
- type is mcq, true_false or short_answer. Mix all three.
- mcq: write 4 options separated by | without letters in front, and give
  only the letter of the correct option (A, B, C or D) in answer.
- true_false: leave options empty; answer is True or False.
- short_answer: leave options empty; answer is one or more accepted
  answers of 1 to 3 words, separated by |.
- difficulty is easy, medium or hard.
- Put double quotes around every value that contains a comma.
- Do not use | inside a question or an option.
```

Save the reply as a `.csv` file with UTF-8 encoding. **Check every answer
before importing: AI can make mistakes.**
