# Ops Toolkit (Retail POS Automation)

Small python toolkit for operational support workflows.

## Tools Included

### 1. Lane -> IP Generator
Generates lane IP addresses based on proxy IP rules.

Example:

Proxy: `10.137.81.1`
Lane: `POS4`
Output: `10.137.81.14`

---

### 2. Incident Assistant
Parses Teams messages like:

`POS1,2,3 ready for patching`

And generates PSExec commands:
psexec\10.137.81.11 C:\deploy\IEM2018Install_POS_IEMAP03
psexec\10.137.81.12 C:\deploy\IEM2018Install_POS_IEMAP03

Supports:

- Copy to clipboard (`--copy`)
- Saving reports (`--report`)

--

## Run

```bash
python main.py



