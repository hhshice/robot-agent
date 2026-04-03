import chromadb

print('Creating Chroma client...')
client = chromadb.PersistentClient(path='rag/chroma_db')

print('Getting collection...')
coll = client.get_or_create_collection(name='agent')

print(f'Collection: {coll.name}')
print(f'Count: {coll.count()}')

print('Done!')
