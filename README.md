# Homework 3: Dictionaries and Translation

In this assignment we will build a dictionary and translation application using hash tables. 

> [!TIP]
> If you get stuck on anything, check back through previous labs first. You can also come to office hours or ask the mailing list for help. The same resource restrictions from labs apply: only course materials, the [Python documentation](https://docs.python.org/3/), and code from previous labs and assignments. AI tools are not allowed.

## Context

[Wiktionary](https://en.wiktionary.org/wiki/Wiktionary:Main_Page) is an open-source dictionary run by the Wikimedia Foundation. It provides descriptions, etymologies, examples, and translations for millions of words in over a hundred languages. We will use this dataset to power our dictionary application and provide descriptions for each word. Since a word can be used in different parts of speech (for example, as a noun, verb, or adverb), we need to provide a description for each possible meaning of the word. In addition, a single word can be translated into different words in other languages depending on its meaning. Our translation will need to provide all possible translations of the given word.

Looking up a word in a dictionary requires knowing the exact spelling of the word, which makes a hash table a great data structure for this application. 

## Part 1: Build a linear probing hash table

The homework repository comes with the file `hashtable.py`, which contains a skeleton for your `HashTable` class. Review this file to make sure you understand what it contains and what you will fill in. Use this skeleton to implement a hash table that uses linear probing to resolve collisions.

Remember that linear probing keeps every entry in a single underlying array and resolves collisions by finding the next available slot, wrapping around to the beginning of the array if needed. When you look up a key, you need to start at the first hash slot and continue scanning until you either find the entry or hit an empty slot. When you remove a key, you need to add a tombstone marker to indicate that there used to be a valid entry there (so that future lookups know they need to keep looking).

### Implement the constructor

Create an underlying data array for your hashtable with an initial size and maximum load factor (the percentage of capacity at which your data array gets resized), both should be configurable as parameters. 

- **Hint:** your underlying array can be of type `list[HashEntry[V] | None]` to store a list of either `None` types or `HashEntry` types. If you find the generics syntax confusing, please ask in office hours, or you can safely remove it (but this might make your types confusing later). Type hints are always there to make your development life easier.

- The initial size determines the length of the underlying array. 
- The load factor determines how many elements the hash table can store before needing to be resized. A load factor of 0.5 means that the hash table can be half full before needing to be resized. 

### Implement `insert(key, value)`

Insert an entry for the key-value pair, resolving any collision via linear probing. Update the table's element count.

- You can use python's `hash()` function to get the hash value for the given key. 
- If the `key` already exists in the hash table, overwrite the current `value` for that key. Do not update the element count.
- Be sure to check the load factor after inserting the value, and resize your data array if it exceeds the threshold.
- If you encounter a tombstone during probing, continue until you find the key (if the item already exists) or an empty slot (if the item does not exist).

### Implement `get(key)`

Look up and return the value for `key`, or `None` if not found. 

- You can also choose to raise an error instead. If you do this, you may want to also add a `contains()` method.

### Implement `delete(key)`

Remove the entry for `key`, using a tombstone rather than clearing the slot outright. Update your element count.

- Usually a hash table can grow and shrink by setting a minimum and maximum target load factor. For simplicity in this assignment, we don't need to shrink our hash table, but you can if you'd like. 
- The template file provides a `TOMBSTONE` placeholder you can use, or you can create your own value.

### Implement `resize()`

Grow the underlying array and reinsert every live entry into it. 

- Do **not** re-insert tombstones, they get removed when resizing. 
- Your resize only needs to grow the array, not shrink it, unless you do the optional work in `delete()`
- When resizing, it is common to double the size of the underlying array. 
- It is also common to use prime numbers for array sizes to make the modulo operation return more distinct values. You don't have to do this, but you can if you'd like.


## Part 2: Build the dictionary

> [!TIP]
> Unzip `wiktionary.zip` to view the `wiktionary.csv` file. The `main()` function in dictionary.py will automatically try to extract it from the zip file if the CSV isn't present.

The homework repository includes `wiktionary.zip`, which contains a CSV file named `wiktionary.csv`. In this file each row contains a single word, its part of speech, and one meaning. Since the same word can have multiple meanings and be used in different parts of speech (e.g., "free" can be a noun, adjective, verb, or adverb), the same word will appear on more than one row. Review the file to ensure you understand the data. 

There are 1.7 million definitions in `wiktionary.csv`, which can take a long time to load. When working with large datasets, it's common to use just a subset of that data for development, so in this assignment I've also included `wiktionary_500.csv`, which contains only 500 common English words. You can use this during development, but your solution must work against the full dataset.

> [!NOTE]
> Wiktionary data is open source and publicly edited. I have tried to filter out offensive words and definitions, but if you see one that you'd prefer not to be in the dataset, please let me know and I will be happy to remove it.


### Load the word definitions

The homework repository includes some skeleton code `dictionary.py`. Implement `load_dictionary()` to instantiate a `HashTable` and populate it with dictionary definitions, using the word as a key.

**Hints:**

- Hash table keys must be unique, so you can't just store one meaning per word. You will need to aggregate all the meanings and parts of speech for that word. 

- Think about all the content you want to include for a single word, given that it needs to hold every part of speech and every possible meaning. 

- Use classes to organize all the different pieces of data associated with a single word.

- One common use for hash tables is when you don't have a class to model your data. Instead, we can use a hash table to store one entry per attribute, keyed by the attribute name. This is how Python's `DictReader` class works, and can often be an easier way to process CSVs than the standard CSV reader. See Python's documentation for details and examples on how to use the [`DictReader`](https://docs.python.org/3/library/csv.html#csv.DictReader). 


### Implement `define(word)`

Look up `word` in your `HashTable` and print every known definition organized by part-of-speech. Format your output however you like as long as it looks nice. Your output doesn't have to look exactly like the example but it should contain the same content. 

- If the word isn't found, print a suitable message.

- Our dataset may be out of date compared to [Wiktionary](https://en.wiktionary.org), but any word you look up should look pretty similar, with maybe some offensive words or definitions not present in our data. 

- Some definitions contain line breaks. These are in the dataset as the newline character `\n`, which you can replace when printing your output.

### Example

```
$ python dictionary.py 
Enter a word to look up: free
free

(adj)
1. (social) Unconstrained.
   - Not imprisoned or enslaved.
   - Generous; liberal.
   - (obsolete) Clear of offence or crime; guiltless; innocent.
   - Without obligations.
   - To be enjoyed by anyone freely.
   - (of a government, country) Upholding individual rights.
   - (software) With no or only freedom-preserving limitations on distribution or modification.
   - (software) Intended for release, and omitting debugging diagnostics, as opposed to a checked version.
2. Obtainable without any payment.
   - (by extension, chiefly used in advertising) Complimentary.
3. (abstract) Unconstrained.
   - (algebra, of an algebraic structure) In any of various technical senses generic, universal.
   - (category theory, of a functor F) Left adjoint to a forgetful functor G; such that any map f:X→G(A) induces a universal map ̄f:F(X)→A.
   - (category theory, of an object) Belonging to the image of some free functor.
   - (group theory, of a group) Having a set of generators which satisfy no non-trivial relations; equivalently, being the group of reduced words on a set of generators.
   - (commutative algebra, of a module) Having a linearly independent set of generators (called a basis).
   - (logic, of a variable) Unconstrained by quantifiers.
   - (programming) Unconstrained of identifiers, not bound.
   - (linguistics) (of a morpheme) That can be used by itself, unattached to another morpheme.
4. (physical) Unconstrained.
   - Unobstructed, without blockages.
   - Unattached or uncombined.
   - Not currently in use; not taken; unoccupied.
   - (botany, mycology) Not attached; loose.
   - (military) Of a rocket or missile: not under the control of a guidance system after being launched.
5. (dated) Ready; eager; acting without spurring or whipping; spirited.
6. (dated) Invested with a particular freedom or franchise; enjoying certain immunities or privileges; admitted to special rights; followed by of.
7. (UK, law, obsolete) Certain or honourable; the opposite of base.
8. (law) Privileged or individual; proprietary.

(adv)
1. (obsolete) Freely; willingly.

(verb)
1. (transitive) To make free; set at liberty; release.
2. (transitive) To rid of something that confines or oppresses. [with from]
3. (transitive, programming) To relinquish (previously allocated memory) to the system.

(noun)
1. (Australian rules football, Gaelic football) Abbreviation of free kick.
2. (soccer) A free transfer.
3. (hurling) The usual means of restarting play after a foul is committed, where the non-offending team restarts from where the foul was committed.
4. (swimming, informal) Abbreviation of freestyle.

(num)
1. (colloquial) Pronunciation spelling of three
```

_Compare to the definition of ["free"](https://en.wiktionary.org/wiki/free) on Wiktionary._


## Part 3: Language translation

In the `translations` directory of the homework repository, there are CSV files containing translations from English to about 20 other languages, one language per file. Each record in the file includes a single English word, its translation in the target language, and a brief description about the sense or meaning of the word in the target language. Every file has the same structure, so review them to be sure you understand the underlying data.

### Load the translation tables

Implement `load_translations()` to read each translation file and create a mapping from the given word in English to that same word in other languages. As with your dictionary, a single English word may have more than one translation in another language, and a language may translate a single word into different English words.

- Read all files in the `translations/` directory and add each translation to a hash table. You can use Python's `os.listdir()` to list all the files in a directory.

- Think about how you want to organize these per-language tables so you can find the right one given a language code, without hardcoding a fixed list of languages into your program. You will need to introduce new `HashTable`s to store this mapping.


### Implement `translate(word, language)`

Print all translations for the given English word in the specified language. If the word isn't found or the language isn't in our database, print a suitable message.

- You can group the results however you wish: by sense, by spelling, or by only including unique words. Do not print duplicate senses and do not duplicate a word for the same sense.

- As with the dictionary, format your results however you like as long as it looks nice. Your output doesn't have to look exactly like the example but it should contain the same content.

- Optionally, you can update your `define()` method to print all known translations of a word across all languages.


### Example
```
$ python dictionary.py 
Enter a word to translate: free
Translation into French:
  libre (not imprisoned)
  libre (unconstrained)
  libre (mathematics: unconstrained)
  libre (unobstructed)
  libre, disponible (not in use)
  libre (without obligations)
  libre (software: with very few limitations on distribution or improvement)
  sans (without)
  gratuitement, gratis, gratos (without needing to pay)
  libérer, dégager, affranchir (to make free, set at liberty)
```

## Part 4: Analyze your hash table

By this part, you have a working hash table that can process a large amount of data. We will analyze it to see how well it performs. Ensure that you have loaded the entire Wiktionary dataset before starting this part (not the smaller extract), since hash table performance is based on the number of entries it contains.

### Instrument hash table operations

Add metrics to your `HashTable` to record the following access statistics:

1. In `get()` and `insert()`, record a count of how many slots were probed before the operation completed. Make sure you also count failed lookups, since they have to probe the hash table until failing to find the entry.

2. In `insert()`, also record whether you encountered a collision hashing the key.

3. Add a method to report the unused capacity of your underlying data array (the number of slots that contain `None` or a tombstone). This can be easily derived from the capacity and element count.

4. Add a method to return or print your statistics.

### Measure performance

To analyze the behavior of your `HashTable`, we will run a series of operations against it and use your instrumentation to measure the results. 

**Test sequence:**

1. **Load performance:** Load your hash table from `wiktionary.csv` and record the number of collisions encountered. 

2. **Average-case lookup performance:** For each word, look it up in your dictionary's hash table. Record the number of slots probed per `get()` call.

3. **Memory overhead:** Record the number of unused slots in your hash table.

4. **Removal performance:** For each word, remove it from your dictionary's hash table. Record the number of elements in the hash table to ensure you have actually removed these words.

5. **Worst-case lookup performance:** For each word, look it up again in your hash table (since none of these will be present, all lookups should fail). Record the number of slots probed per `get()` call.

6. **Load factor impact:** Run the previous test steps again using at least three different load factors (examples: 25%, 50%, 75%) and compare the results.

**Note:** for this part, we don't need your test code, just a writeup of the results. If you used multiple `HashTable` instances, you only need to measure the largest one containing all the Wiktionary entries.


## Analysis

- Analyze the runtime and storage tradeoffs. Which load factor would you recommend using, and why?
- Do you think your hash table performance would change with a different probing mechanism? How about chaining instead of linear probing?
- How many slots were probed in the worst-case lookup compared to the typical case?
- How closely do your probe counts and collision rates compare to what you would expect? 
- Did you discover any bugs in your hash table when you started using it in parts 2 and 3? Describe them.
- How long did you spend on this assignment?

Write your analysis to a file named `answers.txt` in your repository and commit it with the rest of your code.


## Submission instructions

- Ensure you have added your answers to `answers.txt`.
- Run `git add .` to add all changed files to the next commit.
- Run `git commit` to commit your work to the local repository.
- Run `git push` to upload your repository to Github. Please verify that all your work has actually been pushed and is accessible on github or you may not get credit for your work!
- Nothing needs to be submitted to canvas.  Your work will be reviewed and manually graded.

## Acknowledgements

Data comes from [Wiktionary, the Free Dictionary](https://en.wiktionary.org/wiki/Wiktionary) using code from [wiktextract](https://github.com/tatuylonen/wiktextract). 
