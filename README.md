# When does a pendulum stop keeping good time?

Start with a prediction. A one-meter pendulum takes about two seconds per swing
and return. Will releasing it from 60 degrees instead of 5 make it faster or
slower? At what angle will the textbook approximation miss by one percent?

## Windows setup

Extract the entire zip into your own Documents folder. Use your regular Windows
account. Review setup.ps1 together before running it. It uses Windows Package
Manager to install Python 3.13 and Visual Studio Code for your user, then adds
the Microsoft Python and OpenAI Codex extensions. Skip setup if already equipped.
In the folder containing this file, open PowerShell and run

    powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File .\setup.ps1

If Windows blocks scripts or winget is missing, install Python 3.13 from
python.org and VS Code from code.visualstudio.com manually. In Extensions
search for ms-python.python and openai.chatgpt and check the publishers.

Open just this folder in VS Code. In the Command Palette choose Python Select
Interpreter and select Python 3.13. Open pendulum.py and click Run Python File.
No extra packages are needed. Open the Codex sidebar, sign in with your own
ChatGPT account and keep sandboxing and approvals enabled. Review edits together.
Keep private documents, credentials and school records outside this folder.

## First conversation

Ask Codex "Read pendulum.py without editing it. Help me derive the torque
equation. Ask one question at a time and let me explain where the sine comes
from. Then help me understand why the first zero crossing measures a quarter
period."

Next ask for a small change that halves the time step and compares results.
Predict which digits should stay the same. Find the first whole degree where
the measured period exceeds the approximation by 1%. Can you distinguish
numerical error from the error in the physics approximation?

For a reality check, time ten complete swings of a small weight on a string.
Measure from the pivot to the center of the weight. What assumptions failed?
