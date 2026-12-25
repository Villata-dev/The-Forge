import traceback
class CrashLogger:
    def write_report(self, exc, log_path="crash.log"):
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(traceback.format_exc() + "\n")
