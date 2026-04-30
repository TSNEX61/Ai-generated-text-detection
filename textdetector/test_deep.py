import sys
import app

# Force run the function and print the error 
try:
    dl_pipe = app.load_deep_model()
    if dl_pipe is not None:
        print("Success!")
    else:
        print("Function returned None without raising Exception!")
except Exception as e:
    import traceback
    traceback.print_exc()
