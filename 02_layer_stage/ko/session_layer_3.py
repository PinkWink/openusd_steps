text = stage.GetSessionLayer().ExportToString()
for line in text.splitlines():
    if line.startswith("def"):
        print(line)
