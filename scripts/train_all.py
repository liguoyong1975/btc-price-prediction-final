import subprocess, sys, os
os.chdir(os.path.dirname(__file__) + "/..")
subprocess.run([sys.executable, "-m", "src.pipeline.run_short_term"], check=True)
subprocess.run([sys.executable, "-m", "src.pipeline.run_mid_term"], check=True)
print("train_all done")
