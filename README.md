# CartLens

An interactive analysis of 23,486 clothing reviews that compares ratings, recommendations and customer complaints across departments.

**Academic team project · B.M.S. College of Engineering · Kaveri K K and team**

## What the dashboard showed

The team dashboard reported an average rating of **4.20 out of 5**. Under the dashboard’s definition, **10.2%** of reviews were negative. Review length explained only about **0.6%** of rating variation, so a long review alone tells us little about satisfaction.

## Customer Disappointment Index

The team combined two signals scaled from 0 to 1 and gave more weight to ratings.

`CDI = 100 × (0.7 × low-rating signal + 0.3 × negative-language signal)`

A score of 40 does not imply that 40% of customers were disappointed. It is a weighted index for comparison.

**Dataset:** Women’s E-Commerce Clothing Reviews. The project used Python, pandas and Streamlit. This folder excludes customer review records.

## Run the standalone example

The example calculates index scores from fictional normalised inputs. Change either signal to see how much it affects the score. This is a separate illustration of one part of the project. It does not run the original application or reproduce the full experiments.

With Python 3.10 or later, open a terminal in this folder and run the following command. The example needs no packages or network connection.

```bash
python demo.py
```

### Example output

```text
Sample A = 62.0 / 100
Sample B = 38.0 / 100
```
