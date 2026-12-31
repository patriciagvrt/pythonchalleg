# Create a simple interactive help system for Python objects and modules.
from pydoc import render_doc


while True:
    topic = str(input('Help topic (or "exit" to quit): ')).strip()
    if topic.lower() == 'exit':
        break
    if not topic:
        print('Enter a topic or type "exit" to quit.')
        continue

    try:
        print(render_doc(topic))
    except (ImportError, AttributeError, ValueError):
        print(f'No help found for "{topic}".')

print('Help session finished.')
