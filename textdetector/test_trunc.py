import sys
import app

dl_pipe = app.load_deep_model()

# generate a 400 word string
text_trunc = " ".join(["hello"] * 400)
try:
    dl_res = dl_pipe(text_trunc)[0]
    print(dl_res)
except Exception as e:
    import traceback
    traceback.print_exc()

# try 400 words that have long tokens
text_trunc = " ".join(["exacerbated"] * 400)
try:
    dl_res = dl_pipe(text_trunc)[0]
    print(dl_res)
except Exception as e:
    import traceback
    traceback.print_exc()
