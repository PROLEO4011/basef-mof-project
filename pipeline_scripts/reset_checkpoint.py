import json

path = r"C:\Users\Proleo4011\MOF simulator\agent_shared_workspace\htcs_sweep_checkpoint.json"
with open(path, "r") as f:
    d = json.load(f)

ok_results = [r for r in d["results"] if r.get("Status") == "OK"]
ok_ids = [r["Linker_ID"] for r in ok_results]
failed_count = len(d["results"]) - len(ok_results)

print(f"Keeping {len(ok_ids)} OK results, removing {failed_count} failed")

d2 = {"completed": ok_ids, "results": ok_results}
with open(path, "w") as f:
    json.dump(d2, f, indent=2)

print(f"Checkpoint reset. Remaining to process: {219 - len(ok_ids)}")
