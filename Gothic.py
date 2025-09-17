# Gothic v0.4 REPL Prototype with chant command

import json
import time

variables = {}

def shadow(text):
    """Print text with variable substitution"""
    for var in variables:
        text = text.replace(var, str(variables[var]))
    print(text)

def scribe(name, value):
    """Store a value in a variable"""
    variables[name] = value

def echo(name):
    """Print a variable's value"""
    if name in variables:
        print(variables[name])
    else:
        print(f"Variable '{name}' does not exist.")

def lumin(name):
    """Show info about a variable"""
    if name in variables:
        value = variables[name]
        print(f"Variable '{name}' has {len(str(value))} characters. Value: {value}")
    else:
        print(f"Variable '{name}' does not exist.")

def vault(filename):
    """Save variables to a .gothic file"""
    try:
        with open(filename, "w") as f:
            json.dump(variables, f)
        print(f"Variables saved to {filename}")
    except Exception as e:
        print(f"Error saving file: {e}")

def crypt(filename):
    """Load variables from a .gothic file"""
    global variables
    try:
        with open(filename, "r") as f:
            variables = json.load(f)
        print(f"Variables loaded from {filename}")
    except Exception as e:
        print(f"Error loading file: {e}")

def chant(text, delay=0.1):
    """Print text slowly, like chanting"""
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()  # newline after chant

def show_help():
    print("""
Available commands:
shadow "text"        → print text
chant "text"         → print text slowly, like chanting
scribe x = value     → assign variable
spire n:             → repeat commands n times
vault "filename"     → save all variables to a file
crypt "filename"     → load variables from a file
echo var             → print variable value
lumin var            → show variable info (length, value)
help                 → show this message
exit                 → exit REPL
""")

def run_spire(n, lines):
    for _ in range(n):
        for line in lines:
            process_command(line)

def process_command(command):
    command = command.strip()
    
    # shadow command
    if command.startswith("shadow "):
        arg = command[len("shadow "):].strip().strip('"')
        shadow(arg)
    
    # chant command
    elif command.startswith("chant "):
        arg = command[len("chant "):].strip().strip('"')
        chant(arg)
    
    # scribe command
    elif command.startswith("scribe "):
        rest = command[len("scribe "):].strip()
        if "=" in rest:
            name, value = rest.split("=", 1)
            scribe(name.strip(), value.strip().strip('"'))
    
    # echo command
    elif command.startswith("echo "):
        name = command[len("echo "):].strip()
        echo(name)
    
    # lumin command
    elif command.startswith("lumin "):
        name = command[len("lumin "):].strip()
        lumin(name)
    
    # vault command
    elif command.startswith("vault "):
        filename = command[len("vault "):].strip().strip('"')
        vault(filename)
    
    # crypt command
    elif command.startswith("crypt "):
        filename = command[len("crypt "):].strip().strip('"')
        crypt(filename)
    
    # spire command (loop)
    elif command.startswith("spire "):
        parts = command.split(":", 1)
        n = int(parts[0].split()[1])
        if len(parts) > 1:
            # Single-line spire
            run_spire(n, [parts[1].strip()])
        else:
            # Multi-line spire handled in REPL
            return "MULTILINE", n
    
    # help command
    elif command == "help":
        show_help()
    
    # exit command
    elif command == "exit":
        return "EXIT"
    
    else:
        print("Unknown command. Type 'help' for commands.")

def gothic_repl():
    print("Gothic v0.4 REPL. Type 'help' for commands. Type 'exit' to quit.")
    multiline_buffer = []
    spire_mode = False
    spire_count = 0
    
    while True:
        prompt = ">>> " if not spire_mode else "... "
        cmd = input(prompt)
        
        if spire_mode:
            if cmd == "":
                # End of spire block
                run_spire(spire_count, multiline_buffer)
                spire_mode = False
                multiline_buffer = []
            else:
                multiline_buffer.append(cmd)
            continue
        
        result = process_command(cmd)
        if isinstance(result, tuple) and result[0] == "MULTILINE":
            spire_mode = True
            spire_count = result[1]
            multiline_buffer = []
        elif result == "EXIT":
            break

if __name__ == "__main__":
    gothic_repl()
