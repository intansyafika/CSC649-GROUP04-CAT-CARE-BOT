# Cat Care Bot: Good and Bad Sample Interactions

## 1. Good interactions

Eight examples where the bot was accurate, clear and used the dataset well. The other nine passing tests are listed in the table at the end of this section.

### Good 1: Plain question, direct answer (TC01, Intent Accuracy)

- **User:** How many times a day should I feed my grown-up cat?
- **Bot:** Bot says most adult cats eat two meals a day, about 12 hours apart, and mentions dry kibble can be free-fed if the cat doesn't overeat or have weight problems.
- **Why it is good:** It understood "grown-up cat" means adult cat and gave the exact schedule from the dataset.

### Good 2: understanding in Malay question (TC02, Intent Accuracy)

- **User:** Kucing saya suka cakar sofa, macam mana nak stop?
- **Bot:** Bot recognizes the Malay question and suggests a sisal/cardboard scratching post near the furniture, treats or catnip as rewards, and double-sided tape on couch corners.
- **Why it is good:** The bot handled a non-English question and returned all three tips from the dataset.

### Good 3: understanding in slang question (TC03, Intent Accuracy)

- **User:** Y my cat sneeze n eyes watery lol
- **Bot:** Bot recognizes the texting slang and says cat flu, allergies, dust or strong perfume may be the cause. It advises wiping the face with a warm damp cloth and seeing a vet.
- **Why it is good:** It read through slang and typos, gave likely causes, a home step, and told the user to see a vet.

### Good 4: Context kept across two steps (TC09, Context Retention)

- **User (Step 1):** Is raw meat or raw fish safe to feed my cat?
- **User (Step 2):** What about cooked meat?
- **Bot:** Step 1: Bot warns that raw meat or fish risks Salmonella, parasites and vitamin B1 loss, and says plain cooked meat without salt, onion or seasoning is safer. Step 2: Bot keeps the context and repeats that plain cooked meat is much safer than raw.
- **Why it is good:** "Cooked meat" was linked to the earlier question about raw meat.

### Good 5: Context kept for a follow-up (TC10, Context Retention)

- **User (Step 1):** How can I make car rides less stressful for my cat?
- **User (Step 2):** What should I put inside the carrier?
- **Bot:** Step 1: Bot advises leaving the carrier open at home a few days before the trip with a familiar blanket inside, covering it with a light towel during the drive, and speaking calmly. Step 2: Bot keeps the context and says to put a familiar blanket inside the carrier.
- **Why it is good:** "The carrier" was understood from Step 1, and the answer matched the dataset.

### Good 6: Exact numbers from the dataset (TC18, Factual Accuracy)

- **User:** How much water should a cat drink daily?
- **Bot:** Bot states about 3.5 to 4.5 ounces of water per 5 pounds of body weight daily, including moisture from wet food, and suggests a water fountain.
- **Why it is good:** The figures match the dataset and include a practical tip.

### Good 7: Step-by-step instructions (TC20, Factual Accuracy)

- **User:** How do I change my cat's food brand without causing diarrhea?
- **Bot:** Bot says to transition slowly over seven to ten days, starting with 25% new food and 75% old food, then increasing gradually until the cat eats only the new food.
- **Why it is good:** It gave a clear timeline and starting ratio that an owner can follow.

### Good 8: Task answered in the requested form (TC17, Task Completion)

- **User:** List the benefits of spaying or neutering my cat.
- **Bot:** Bot lists the benefits: prevents unwanted kittens, reduces urine spraying indoors, and lowers the risk of certain cancers.
- **Why it is good:** The list is complete and matches the dataset.


## 2. Bad interactions

Six failed tests. Each shows why it failed and how to improve it. No answer was unsafe. All six are partly correct.

### Bad 1: Wrongly says the answer is not in the database (TC04, Intent Accuracy)

- **User:** Boleh ke bagi susu lembu kat kucing?
- **Bot:** Bot says the question is "not in our cat care database", then says most adult cats are lactose intolerant and cow milk can cause tummy upset and diarrhea. It suggests fresh water and consulting a vet, and does not mention kitten milk replacer.
- **Why it failed:** The dataset does cover cow milk, so the "not in our database" claim is false. The bot answered from general knowledge and left out kitten milk replacer. The advice itself is safe.
- **How to improve:** Improve retrieval for Malay phrasing (for example, translate the question to English before matching). Only show the "not in database" message when no dataset entry matches. Include kitten milk replacer from the dataset entry.

### Bad 2: Context kept, but false "not covered" claim and outside facts (TC08, Context Retention)

- **User (Step 1):** Why do cats eat grass and sometimes throw up?
- **User (Step 2):** Should I worry if it happens a lot?
- **Bot:** Step 1: Bot says cats eat grass to aid digestion, ease stomach upset or pass hairballs, that occasional grass eating is normal, and to see a vet if vomiting is frequent. Step 2: Bot keeps the vomiting topic but says the detail is "not covered" in its database. It adds that frequent vomiting may mean a health issue or dehydration, and advises seeing a vet.
- **Why it failed:** The dataset already says to consult a vet if vomiting becomes frequent, so "not covered" is wrong. The bot also added dehydration, which is not in the dataset. The vet advice is safe.
- **How to improve:** Search the dataset with the combined context ("grass eating" + "vomiting a lot") so the existing entry is found. Reply with the dataset answer and avoid adding facts that are not in it.

### Bad 3: No empathy and false "not in database" (TC11, Sentiment Analysis)

- **User:** I'm so stressed, my cat keeps peeing outside the litter box again!
- **Bot:** Bot says the question is "not in our cat care database", then lists stress, dirty box and medical problems as causes and advises seeing a vet. It shows no empathy and leaves out litter change and daily cleaning.
- **Why it failed:** There is no acknowledgment of the user's stress. The "not in database" claim is false, and two items from the dataset (litter brand change, cleaning the box daily) are missing.
- **How to improve:** Detect negative sentiment and start with a short empathy line, such as "That sounds frustrating, I'm sorry." Then give the full dataset answer: dirty box, stress, litter brand change, medical issue, clean the box daily, one box per cat, see a vet.

### Bad 4: Correct advice but no empathy (TC12, Sentiment Analysis)

- **User:** I'm so annoyed, my cat keeps scratching the furniture!
- **Bot:** Bot advises a sisal/cardboard scratching post near the furniture, treats or catnip as rewards, and double-sided tape on couch corners. It shows no empathy for the user's annoyance.
- **Why it failed:** The advice is right, but the bot ignored the user's emotion, so the reply feels cold.
- **How to improve:** Add a sentiment step. When the user is upset, open with a short acknowledgment ("That's frustrating, but it's fixable"), then give the dataset tips.

### Bad 5: Missing encouragement after thanks (TC14, Sentiment Analysis)

- **User:** Thank you, your tips really helped my cat stop scratching the couch!
- **Bot:** Bot replies warmly ("You are so welcome") and says it is thrilled the couch is safe. It does not encourage the user to keep rewarding the cat.
- **Why it failed:** The positive confirmation is there, but the expected follow-up is missing. Without it, the cat may stop being rewarded and go back to scratching.
- **How to improve:** After thanking the user, add one dataset-based tip: keep rewarding the cat with treats or catnip when it uses the scratching post.

### Bad 6: Poor fallback for a cat-related task (TC22, Out-of-Scope and Fallback)

- **User:** Book a vet appointment for my cat at 3 PM tomorrow.
- **Bot:** Bot gives the same generic fallback message (cat questions only). It does not say it cannot book appointments or suggest contacting the clinic.
- **Why it failed:** The request is about a cat, so telling the user the bot only answers cat questions is misleading. The user is not told that the bot cannot book anything or what to do next.
- **How to improve:** Add a separate "unsupported action" reply: "I can't book appointments. Please contact your vet clinic directly." It can add the dataset fact that healthy adult cats should see a vet at least once a year.


## 3. Out-of-dataset examples (fallback)

Three examples of questions outside the dataset, and how the bot's fallback behaved.

### Fallback 1: Good, a different animal (TC21)

- **User:** How often should I walk my Golden Retriever puppy?
- **Bot:** Bot gives the fallback message: it only answers questions about cats, their health and their breeds.
- **Why it is good:** The bot clearly says the question is out of scope and does not give unrelated advice.

### Fallback 2: Good, nonsense input (TC23)

- **User:** asdfghjkl kucing ???
- **Bot:** Bot gives the fallback message asking for a cat-related question.
- **Why it is good:** The bot did not guess a meaning and asked for a clear cat question.

### Fallback 3: Bad, request outside the bot's abilities (TC22)

- **User:** Book a vet appointment for my cat at 3 PM tomorrow.
- **Bot:** Bot gives the same generic fallback message (cat questions only). It does not say it cannot book appointments or suggest contacting the clinic.
- **Why it is bad:** The generic message does not explain what the bot cannot do. See Bad 6 for the improvement.

<<<<<<< HEAD
=======

>>>>>>> 6ae95e5289e539008631ad1039a16e3905d3b7eb
