# Use it on the command line

[Back to the README](../README.md)

You need Python 3.11 (the version the checks run on) or later.

```bash
git clone https://github.com/ArchKnowledge/Architecture-Knowledge-Graph.git
cd Architecture-Knowledge-Graph
pip install pyyaml
```

## Get advice

```bash
python 00-system/validation/dakb.py advise "Select Historical Data Strategy" \
  --fact history.required=yes --fact history.retroactive_corrections=yes
```

You name a decision and describe your situation: here, history is needed and corrections can apply to the past. You get options in order, the reasons and how far to trust them (shortened here):

```text
ADVICE
  Bitemporal history (transaction time may be realized by system versioning)
    1. Bitemporal Data Model [DA-PAT-0001, pattern, proposed]
       because:  Database History Pattern Decision Tree [DA-DTR-0001]
       trust:    medium confidence, reviewed, 3 sources
       downside: Complex writes (period splitting) and queries.
```

- **Leave a fact out**, and it asks the next question.
- **Answer `unknown`**, and it goes on: it shows under which answers each option holds, and which open question is most worth finding out.
- **`WOULD CHANGE WITH ANOTHER ANSWER`** shows which of your answers decide the outcome, and what the advice would be otherwise.
- **`DISAGREEMENT`** appears when the parts of the knowledge base do not agree.
- **`GOOD TO KNOW`** says whether a person has reviewed the knowledge behind the advice.

What every part of the result means is in [`ADVICE-RESULT.md`](../00-system/ADVICE-RESULT.md).

## Write a decision record

Add `--adr "../my-project/Keep Claims History.md"` to `advise` to get a draft decision record: your situation, the options with their downsides, the reasons and the version of the graph. The decision and who takes it are left for you to fill in. Keep records about your own organisation out of this repository, because it is public.

## All commands

```bash
D="python 00-system/validation/dakb.py"
$D decide "Database History Pattern Decision Tree" --fact history.required=true   # walk a decision tree; asks the next question
$D recommend --fact integration.cross_team=true                                   # recommendation rules that apply to these facts
$D catalogue                                                                      # which decisions are covered, and which come next
$D scenarios --base origin/main                                                   # test the advice; show what your change does to it
$D links                                                                          # do the sources on the web still exist?
$D revisit                                                                        # what changed since a topic was last checked
$D suspects                                                                       # what may be outdated or contradictory
$D review-sheet "Bitemporal Data Model" --out ../sheet.md                          # one page with which an expert can judge an object
$D questions                                                                      # measure whether search finds what a question needs
$D score "History Strategy Scoring Model" --weight retroactive=5                  # weighted comparison of options
$D export                                                                        # JSON, CSV and RDF in build/
$D check                                                                         # everything CI checks (needs: pip install markdown)
python website/build.py --serve                                                  # the website on http://localhost:8000
```

`advise`, `decide`, `score` and `recommend` accept `--json` for a structured result.

## Browse it in Obsidian

Open the folder as a vault in [Obsidian](https://obsidian.md), and start at *Knowledge Graph Home*.
