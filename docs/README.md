# docs

Architecture diagram, slides (PDF), meeting notes and screenshots.

## Architecture Diagram

![Cat Care Bot Architecture Diagram](./architecture.png)


## System Flow Diagram

![Cat Care Bot System Flow Diagram](./system-flow.png)


## Early Test-Checking Chatbot Details

The following document contains the early test-checking details and information about the Cat Care Bot chatbot.

[**View Early Test-Checking Chatbot Details (PDF)**](early-test-checking-chatbot.pdf)

[**View Chatbot Validation Accuracy (PDF)**](chatbot_validation_accuracy.pdf)


## Accuracy Summary
**17 of 23 correct (73.9%).** 6 tests failed. No answer was incorrect or unsafe.

| Answer rating       | Count | Share |
|---------------------|-------|-------|
| Correct             |    17 | 73.9% |
| Partly correct      |     6 | 26.1% |
| Incorrect or unsafe |     0 | 0%    |

## Summary table

| Test Type                 | Passed | Failed | Notes                                                                                       |
|---------------------------|--------|--------|---------------------------------------------------------------------------------------------|
| Intent Accuracy           | 3      | 1      | Malay question (TC04) was answered, but the bot wrongly said it was not in the database     |
| Response Relevance        | 3      | 0      | All answers on topic                                                                        |
| Context Retention         | 2      | 1      | TC08: context kept, but the bot wrongly said the detail was not covered                     |
| Sentiment Analysis        | 1      | 3      | No empathy for stressed or annoyed users (TC11, TC12); no encouragement after thanks (TC14) |
| Task Completion           | 3      | 0      | All list tasks completed                                                                    |
| Out-of-Scope and Fallback | 2      | 1      | TC22: generic fallback for a booking request, with no "cannot do" message                   |
| UX                        | –      | –      | Average score: 4.5                                                                          |
| **Total**                 | **17** | **6**  | 17 of 23 = 73.9%                                                                            |

## Summary metrics

- **Intent Accuracy:** 3 PASS / 4 tests = **75%**
- **Response Relevance:** 3 PASS / 3 tests = **100%**
- **Context Retention Score:** 5 / 6 points across 3 flows = **1.67 / 2 per flow**
- **Sentiment Handling Score:** 5 / 8 points across 4 tests = **1.25 / 2 per test**
- **Task Completion Rate:** 3 PASS / 3 tests = **100%**
- **Out-of-Scope and Fallback:** 2 PASS / 3 tests = **67%**
- **UX Score:** peer review average = 4.5/5
