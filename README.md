# carryover.pub

The site of the paper *Carryover Effects in KV Caches Reused in Agentic Workflows and RL Training*, by Hossain Pazooki, Vikram Nadathur, Lingyuan Yan, Samuel Alake, Muhammad Zain Asad, Emerson Yu, Ritvik Aggarwal and Md Farhan Ishmam.

A carryover effect occurs when a model reads a KV cache that another computation wrote: the text or the weights differ from the writer's, and the reader's next-token predictions shift as a result. The paper asks what predicts the size of this effect, and measures it in two pre-registered records: agent handoffs and policy updates. It compares the reader's predictions under the reused cache with its predictions under a fresh one. These are agreement results. The paper leaves open how large a shift is acceptable; it does not measure latency, and it makes no claim about savings.

Two pages. The paper page, `index.html`, is built: `python build.py` writes it from `template.html`, and refuses if `data/figures.json` does not match its digest in `data/MANIFEST`; `python build.py --check` says whether the committed page is what `build.py` makes. Nothing on the paper page is computed here. The blog, `blog/index.html`, is one hand-written page for a general technical reader. Neither page reads `data/figures.json`.

The paper's two public records:
[linear-ceiling](https://github.com/hossainpazooki/linear-ceiling) (agent handoffs) and [lag-ladder](https://github.com/hossainpazooki/lag-ladder) (policy updates).
