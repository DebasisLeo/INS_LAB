Objective
The main goal of this lab was to understand the weaknesses of classic encryption methods (Caesar Cipher and Monoalphabetic Substitution Cipher) and break them using C++ programs without knowing the secret keys beforehand.
Checkpoint 1: Breaking the Caesar Cipher
Given Ciphertext
odroboewscdrolocdcwkbdmyxdbkmdzvkdpybwyeddrobo
My Approach & Thought Process
1. Understanding the Weakness:
2. The Caesar cipher is very weak because it simply shifts each letter of the alphabet by a fixed number of positions. Since there are only 26 letters in the English alphabet, there are only 25 possible shifts (excluding shift 0, which gives the original text).
3. Choosing the Attack Method (Brute-Force):
4. Because the key space is so small (only 25 possibilities), I didn't need any complex statistical analysis. I wrote a C++ program to run a Brute-Force Attack that loops through all shift values from 1 to 25 and prints every possible decrypted text.
5. Finding the Plaintext:
6. After running the program and checking the 25 outputs, Shift = 10 produced a meaningful English sentence without spaces.
Decrypted Output
- Plaintext: ethereumisthebestsmartcontractplatformoutthere
- Readable Text: "Ethereum is the best smart contract platform out there"


Checkpoint 2: Breaking Monoalphabetic Substitution Ciphers
Unlike the Caesar cipher, a substitution cipher maps each letter to another random letter. This creates $26!$ possible keys, which makes a brute-force attack impossible. To break these two ciphers, I used Frequency Analysis along with Pattern and Word Recognition.
Step 1: Frequency Analysis
In standard English text, some letters appear much more often than others (for example: e is around 12.22%, t is 9.67%, a is 8.05%, o is 7.63%, and n is 6.95%). I first counted how many times each letter appeared in both ciphertexts to get an idea of which ciphertext letters might represent e, t, a, and o.
Part A: Attacking Cipher-1
My Approach & Thought Process
1. Looking at Single-Letter Words:
2. In English, a single-letter word is almost always a or i. Looking at Cipher-1, the letter p appeared alone multiple times (p xpkcaqvnpk pfg, tpw, etc.), and af appeared at the very beginning (af p ..., af ipqe ...). This strongly suggested that af = in and p = a.
3. Guessing Common Short Words:
  - The word cei appeared frequently. Since i had a very high frequency, I guessed cei = the (c = t, e = h, i = e).
  - With p = a and f = n, the word pfg became an_ $\rightarrow$ and (g = d).
  - Similarly, cepc became th_t $\rightarrow$ that (p = a).
  - Words ending in afm became _in_ $\rightarrow$ -ing (m = g), such as vfgikrcpfgafm = understanding.
4. Filling in the Remaining Letters:
5. Once common words like the, and, that, in, his, would, could were revealed, I gradually filled in the missing letters by reading the partial sentences and recognizing familiar words (like psychohistory, mathematics, seldon, research) until the full mapping was complete.
Recovered Key (Cipher a-z $\rightarrow$ Plain)
iztohndbeqrkglmacsvwfuypzz

Decrypted Output (Cipher-1)
in a particular and, in each case, different way, these four were indispensable to him--yugo amaryl, because of his quick understanding of the principles of psychohistory and of his imaginative probings into new areas. it was comforting to know that if anything happened to seldon himself before the mathematics of the field could be completely worked out--and how slowly it proceeded, and how mountainous the obstacles--there would at least remain one good mind that would continue the research


Part B: Attacking Cipher-2
My Approach & Thought Process
1. Identifying High-Frequency Words:
2. In Cipher-2, the 3-letter word klu repeated many times throughout the passage. Matching it with the highest frequency letters (u was the most frequent letter), I mapped klu = the (k = t, l = h, u = e).
3. Using Short Words and Apostrophes:
  - The single-letter word o appeared several times, so I mapped o = a.
  - Knowing o = a, the frequent 3-letter word omj became a__ $\rightarrow$ and (m = n, j = d).
  - The word toz appeared very often in past-tense sentences, which easily matched was (t = w, o = a, z = s).
  - Punctuation gave huge clues: czm'k became isn't (c = i), and aceah'z became bilbo's (a = b, e = l, h = o).
4. Completing the Key:
5. From words like bilbo, baggins, hobbits, frodo, and september 22nd, the rest of the alphabet mapping fell into place very quickly.
Recovered Key (Cipher a-z $\rightarrow$ Plain)
bxiclzyohdthngavukfwermzps

Decrypted Output (Cipher-2)
bilbo was very rich and very peculiar, and had been the wonder of the shire for sixty years, ever since his remarkable disappearance and unexpected return. the riches he had brought back from his travels had now become a local legend, and it was popularly believed, whatever the old folk might say, that the hill at bag end was full of tunnels stuffed with treasure. and if that was not enough for fame, there was also his prolonged vigour to marvel at. time wore on, but it seemed to have little effect on mr. baggins. at ninety he was much the same as at fifty. at ninety-nine they began to call him well-preserved; but unchanged would have been nearer the mark. there were some that shook their heads and thought this was too much of a good thing; it seemed unfair that anyone should possess (apparently) perpetual youth as well as (reputedly) inexhaustible wealth. it will have to be paid for, they said. it isn't natural, and trouble will come of it! but so far trouble had not come; and as mr. baggins was generous with his money, most people were willing to forgive him his oddities and his good fortune. he remained on visiting terms with his relatives (except, of course, the sackville-bagginses), and he had many devoted admirers among the hobbits of poor and unimportant families. but he had no close friends, until some of his younger cousins began to grow up. the eldest of these, and bilbo's favourite, was young frodo baggins. when bilbo was ninety-nine he adopted frodo as his heir, and brought him to live at bag end; and the hopes of the sackville- bagginses were finally dashed. bilbo and frodo happened to have the same birthday, september 22nd. you had better come and live here, frodo my lad, said bilbo one day; and then we can celebrate our birthday-parties comfortably together. at that time frodo was still in his tweens, as the hobbits called the irresponsible twenties between childhood and coming of age at thirty-three

Comparison: Which Input Was Easier to Break and Why?

Cipher-2 was much easier to break than Cipher-1. Here are the main reasons why:
1. Length of the Ciphertext:
2. Cipher-2 is much longer (over 1,500 letters) compared to Cipher-1 (around 390 letters). In frequency analysis, longer texts follow the standard English letter frequency distribution much more closely. In Cipher-1, because the text was short, letters like i and p appeared almost the same number of times, making initial guesses harder.
3. Repetition of Common Words:
4. Because Cipher-2 is a long story paragraph, common words like the (klu), and (omj), was (toz), his (lcz), and he (lu) repeated dozens of times, making them stand out immediately.
5. Better Structural Clues:
6. Cipher-2 contained apostrophes (isn't, bilbo's), hyphenated words (well-preserved, thirty-three), and a date (september 22nd), which acted as easy shortcuts to confirm letter mappings.

Conclusion
In this lab, I successfully broke both the Caesar cipher and the Monoalphabetic Substitution ciphers using C++. This experiment showed that classic ciphers are not secure for modern use because small key spaces can be brute-forced easily, and simple substitution ciphers leak statistical patterns of the English language that can be broken using frequency analysis.