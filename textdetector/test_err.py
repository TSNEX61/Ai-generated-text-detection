import app

dl_pipe = app.load_deep_model()

text_trunc = "hello " * 600

try:
    dl_res = dl_pipe(text_trunc)[0]
    print(dl_res)
except Exception as e:
    import traceback
    traceback.print_exc()

# Test with truncation=True
try:
    dl_res = dl_pipe(text_trunc, truncation=True, max_length=512)[0]
    print("With truncation:", dl_res)
except Exception as e:
    print("Failed with truncation")
