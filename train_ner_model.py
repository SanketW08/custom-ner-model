import spacy
import random
from spacy.training.example import Example

train_data = [
    ("BANK ABC did a deal for 200 mio USD", {"entities": [(0, 8, 'Counterparty'), (27, 36, 'Notional')]}),
    ("Counterparty was BANK ABC with notional 200 mio", {"entities": [(17, 25, 'Counterparty'), (40, 49, 'Notional')]}),
    ("BANK XYZ agreed on 500 mio terms", {"entities": [(0, 8, 'Counterparty'), (21, 30, 'Notional')]}),
]

nlp = spacy.blank("en")
ner = nlp.add_pipe("ner")

for _, annotations in train_data:
    for ent in annotations["entities"]:
        ner.add_label(ent[2])

optimizer = nlp.begin_training()

for itn in range(50):
    random.shuffle(train_data)
    losses = {}
    for text, annotations in train_data:
        example = Example.from_dict(nlp.make_doc(text), annotations)
        nlp.update([example], drop=0.2, sgd=optimizer, losses=losses)
    print(f"Iter {itn} Losses: {losses}")

nlp.to_disk("custom_ner_model")


nlp_model = spacy.load("custom_ner_model")
doc = nlp_model("BANK ABC offered 200 mio USD in a trade")
for ent in doc.ents:
    print(ent.label_, "-", ent.text)
