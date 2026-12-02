This is summarization plugin design around abstractive
summarization using T5 model.

Usage:
    import asyncio
    from peyro-summarizer.run import summarizer
    
    # "path" is the full path of the document
    result = asyncio.run(summarizer(path))
    # The result format is of the form:
    #    {"message": "....", "success": bool, "path": "..."}
    