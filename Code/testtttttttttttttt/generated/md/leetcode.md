# LeetCode

**Track:** `leetcode`
**Type:** skill
**Source stats:** 138 content boxes, 130 content edges, 18 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. What is LeetCode

LeetCode is an online platform with hundreds of coding problems used by software engineers to prepare for technical interviews. Companies like Google, Meta, Amazon, and Microsoft use similar problems in their hiring process to evaluate how candidates think th…

  - [LeetCode](https://leetcode.com/)
  - [What I Learned From LeetCode](https://tenmilesquare.com/resources/software-development/what-i-learned-from-leetcode/)

- **JavaScript** `(layout)`
  - JavaScript is a solid choice if you already use it professionally or are preparing for frontend-focused roles. Its array methods and object literals are expressive, and most algor…
  - [Visit the Dedicated JavaScript Roadmap](https://roadmap.sh/javascript)
- **Ruby** `(layout)`
  - Ruby is an expressive, readable language with clean syntax and strong built-in enumerable methods that make array and hash manipulation concise. It is less common in technical int…
  - [Visit the Dedicated Ruby Roadmap](https://roadmap.sh/ruby)
- **C++** `(layout)`
  - C++ is the language of choice for competitive programmers and is common in companies where raw performance matters, such as systems, gaming, or high-frequency trading. It has the…
  - [Visit the Dedicated C++ Roadmap](https://roadmap.sh/cpp)
  - [Learn C++ – Skill up with our free tutorials](https://www.learncpp.com/)

## 2. What are coding patterns?

Coding patterns are recurring problem-solving strategies that apply across many different problems. Instead of memorizing solutions, you learn to recognize the structure of a problem and match it to a pattern you already know. Once you internalize around fift…

  - [Don’t Just LeetCode; Follow the Coding Patterns Instead](https://levelup.gitconnected.com/dont-just-leetcode-follow-the-coding-patterns-instead-4beb6a197fdb)
  - [Data Structure and Algorithm Patterns for LeetCode Interviews](https://www.youtube.com/watch?v=Z_c4byLrNBU)

- **Rust** `(layout)`
  - Rust is a systems programming language focused on memory safety and performance without a garbage collector. It is gaining popularity for roles in systems programming, WebAssembly…
  - [Visit the Dedicated Rust Roadmap](https://roadmap.sh/rust)

## 3. Pick a language

For LeetCode and technical interviews, the language you use matters less than how well you know it. Pick one language and stick with it throughout your preparation. Switching between languages wastes time and splits your focus. What interviewers care about is…

- **Python**
  - Python is the most popular language for LeetCode preparation and for good reason. Its syntax is concise, its built-in data structures like lists, dictionaries, and sets map direct…
  - [Visit the Dedicated Python Roadmap](https://roadmap.sh/python)
- **Java**
  - Java is one of the most commonly used interview languages, especially at large companies with backend and enterprise codebases. Its type system is verbose but explicit, and the st…
  - [Visit the Dedicated Java Roadmap](https://roadmap.sh/java)
- **C**
  - C is a general-purpose, procedural programming language that provides low-level access to system memory and efficient mapping to machine instructions. It is known for its minimali…
  - [Visit the Dedicated C Roadmap](https://roadmap.sh/c)
- **Go**
  - Go is a statically typed, compiled language designed for simplicity and performance. It is increasingly popular in backend and infrastructure roles and is commonly used at compani…
  - [Visit the Dedicated Go Roadmap](https://roadmap.sh/golang)

## 4. Arrays & Hashing

Arrays and hash maps are the building blocks of almost every algorithm problem. Before learning any pattern, you need to be comfortable navigating an array and reaching for a hash map when you need fast lookups. Most problems in this stage are solved in one o…

  - [DSA Arrays](https://www.w3schools.com/dsa/dsa_data_arrays.php)
  - [DSA Hash Tables](https://www.w3schools.com/dsa/dsa_theory_hashtables.php)
  - [Learning Data Structures](https://medium.com/@ashissh.dev/learning-data-structures-arrays-and-hash-tables-6ced329a9189)
  - [Ep.1 - Arrays & Hashing](https://www.youtube.com/watch?v=nET1jqI_Ntk)

- **Two Sum**
  - You are given an array of integers and a target number. The goal is to find two numbers in the array that add up to the target and return their positions. The naive approach check…
  - [Two Sum - LeetCode](https://leetcode.com/problems/two-sum/description/)
  - [Two Sum - Leetcode 1 - Hashmaps & Sets (Python)](https://www.youtube.com/watch?v=aRE7Nxb3Qfs)
- **Valid Anagram**
  - Given two strings, decide if one is an anagram of the other, meaning both contain the exact same characters with the same frequency. The trick is not to sort (which works but is s…
  - [Valid Anagram - LeetCode](https://leetcode.com/problems/valid-anagram/description/)
  - [Valid Anagram | LeetCode problem 242 | Top 150 interview question series](https://backoffice.roadmap.sh/tree/leetcode)
- **Contains Duplicate**
  - Given an array, return true if any value appears more than once. The brute force compares every pair, but a hash set lets you check for duplicates in a single pass. Simple as it s…
  - [Contains Duplicate - LeetCode](https://leetcode.com/problems/contains-duplicate/description/)
  - [Contains Duplicate](https://www.youtube.com/watch?v=a1_r3cLQ6wg)
- **Group Anagrams**
  - Given a list of strings, group together all strings that are anagrams of each other. Since anagrams share the same characters, sorting each string gives a common key you can use i…
  - [Group Anagrams - LeetCode](https://leetcode.com/problems/group-anagrams/description/)
  - [Group Anagrams](https://www.youtube.com/watch?v=eDmxPfVa81k)
- **Top K Frequent Elements**
  - Given an array and a number k, return the k most frequent elements. You could sort by frequency, but the optimal approach uses bucket sort. Since no element can appear more times…
  - [Top K Frequent Elements - LeetCode](https://leetcode.com/problems/top-k-frequent-elements/description/)
  - [Top K Elements in 6 minutes](https://www.youtube.com/watch?v=6_v6OoxvMOE)
- **More Exercises**
  - Below you can find other popular questions covering Arrays & Hashing. Work through these once you are comfortable with the five above.
  - [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
  - [Valid Sudoku](https://leetcode.com/problems/valid-sudoku/)
  - [Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/)
  - +2 more

## 5. Two Pointers

Two pointers is the first real pattern you will learn, and it is one of the most reusable. The idea is simple: instead of checking every pair of elements with nested loops, you place one pointer at each end of a sorted structure and move them toward each othe…

  - [Mastering Problem Solving: Two Pointers](https://medium.com/@elfrmkr98/mastering-problem-solving-two-pointers-technique-23dafb17e90b)
  - [Two Pointers in 7 minutes](https://www.youtube.com/watch?v=QzZ7nmouLTI)

- **Valid Palindrome**
  - Given a string, determine if it reads the same forward and backwards after removing non-alphanumeric characters and ignoring case. Two pointers start at each end and move inward,…
  - [Valid Palindrome - LeetCode](https://leetcode.com/problems/valid-palindrome/description/)
  - [Valid Palindrome - LeetCode 125 | Two Pointers](https://www.youtube.com/watch?v=pf5RT8Oi7rk)
  - [LeetCode Valid Palindrome](https://www.youtube.com/watch?v=rYyn9Vc-dBQ)
- **3Sum**
  - Given an array of integers, find all unique triplets that sum to zero. You sort the array first, then for each element use two pointers to find pairs that complete the triplet. Th…
  - [3Sum - LeetCode](https://leetcode.com/problems/3sum/description/)
  - [3Sum (Updated Solution)](https://www.youtube.com/watch?v=TBePcj8DgxM)
  - [3 Sum (LeetCode 15)](https://www.youtube.com/watch?v=cRBSOz49fQk&t=39s)
- **Container With Most Water**
  - Given an array of bar heights, find two bars that together with the x-axis form a container holding the most water. You start with the widest possible container and move the point…
  - [Container With Most Water - LeetCode](https://leetcode.com/problems/container-with-most-water/description/)
  - [Container With Most Water - Leetcode 11](https://www.youtube.com/watch?v=Y_4_or0Sc7I)
  - [Container With Most Water | Detailed Explanation](https://www.youtube.com/watch?v=mVkyZzmuQmg)
- **Trapping Rain Water**
  - Given an array of bar heights representing an elevation map, compute how much water can be trapped between the bars after rain. For each position, the water level is determined by…
  - [Trapping Rain Water - LeetCode](https://leetcode.com/problems/trapping-rain-water/description/)
  - [How to Solve Trapping Rainwater in 2 MINUTES](https://www.youtube.com/watch?v=Gu6Iu4q2sd8)
  - [Trapping Rain Water](https://www.youtube.com/watch?v=KFdHpOlz8hs)
- **Two Sum II**
  - Given a sorted array, find two numbers that add up to a target and return their positions. Because the array is sorted, you can use two pointers starting from each end and move th…
  - [Two Sum II - Input Array Is Sorted - LeetCode](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/description/)
  - [Two Sum II - Leetcode 167](https://www.youtube.com/watch?v=ciPrKYoOQkI)
  - [\[Java\] Leetcode 167. Two Sum II](https://www.youtube.com/watch?v=CWUnvUJ29zw)
- **More Exercises**
  - Below you can find other popular questions covering Two Pointers. Work through these once you are comfortable with the five above.
  - [Sort Colors](https://leetcode.com/problems/sort-colors/)
  - [Move Zeroes](https://leetcode.com/problems/move-zeroes/)
  - [Remove Duplicates from Sorted Array](https://leetcode.com/problems/remove-duplicates-from-sorted-array/)
  - +2 more

## 6. Stacks

A stack is the right tool whenever you need to process elements in a last-in-first-out order, or when you need to track something that will be resolved later. Many stack problems involve matching pairs, maintaining a running minimum or maximum, or deferring a…

  - [DSA Stacks](https://www.w3schools.com/dsa/dsa_data_stacks.php)
  - [wtf is “the stack” ?](https://www.youtube.com/watch?v=CRTR5ljBjPM)

- **Valid Parentheses**
  - Given a string of brackets, determine if it is valid, meaning every opening bracket is closed by the same type in the correct order. You push opening brackets onto a stack and pop…
  - [Valid Parentheses - LeetCode](https://leetcode.com/problems/valid-parentheses/description/)
  - [Valid Parentheses (LeetCode 20)](https://www.youtube.com/watch?v=TaWs8tIrnoA)
  - [Valid Parentheses - Leetcode 20 - Stacks (Python)](https://www.youtube.com/watch?v=7-_V-ufnF4c)
- **Min Stack**
  - Design a stack that supports push, pop, top, and retrieving the minimum element, all in O(1) time. The trick is to maintain a second stack that tracks the current minimum at each…
  - [Min Stack - LeetCode](https://leetcode.com/problems/min-stack/description/)
  - [Min Stack (LeetCode 155)](https://www.youtube.com/watch?v=lkYzexIVlOY)
  - [Min Stack - Leetcode 155 - Stacks (Python)](https://www.youtube.com/watch?v=RfMroCV17-4)
- **Daily Temperatures**
  - Given an array of daily temperatures, return an array where each element is the number of days until a warmer temperature. A monotonic stack stores indices of temperatures in decr…
  - [Daily Temperatures - LeetCode](https://leetcode.com/problems/daily-temperatures/description/)
  - [Daily Temperatures (LeetCode 739)](https://www.youtube.com/watch?v=ekFs9Nb2RNQ)
  - [Daily Temperatures - Leetcode 739](https://www.youtube.com/watch?v=_ZEvmycwXHs)
- **Generate Parentheses**
  - Given n, generate all combinations of well-formed parentheses. You build strings recursively, adding an opening bracket if you still have some left and a closing bracket only if i…
  - [Generate Parentheses - LeetCode](https://leetcode.com/problems/generate-parentheses/description/)
  - [LeetCode 22. Generate Parentheses](https://www.youtube.com/watch?v=qBbZ3tS0McI)
  - [Generate Parentheses - Leetcode 22](https://www.youtube.com/watch?v=oC4saZRNwfI)
- **Largest Rectangle in Histogram**
  - Given an array of bar heights, find the area of the largest rectangle that fits in the histogram. A monotonic stack tracks bars in increasing order of height, and each time a shor…
  - [Largest Rectangle in Histogram - LeetCode](https://leetcode.com/problems/largest-rectangle-in-histogram/description/)
  - [Largest Rectangle in Histogram](https://www.youtube.com/watch?v=ZGMw8Bvpwd4)
  - [L12. Largest Rectangle in Histogram | Stack and Queue Playlist](https://www.youtube.com/watch?v=Bzat9vgD0fs)
- **More Exercises**
  - Below you can find other popular questions covering Stack. Work through these once you are comfortable with the five above.
  - [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)
  - [Car Fleet](https://leetcode.com/problems/car-fleet/)
  - [Asteroid Collision](https://leetcode.com/problems/asteroid-collision/)
  - +2 more

## 7. Binary Search

Binary search is not just for finding an element in a sorted array. It is a general technique for eliminating half the search space at each step, and it applies whenever you can define a condition that splits possible answers into a valid half and an invalid…

  - [Binary Search](https://www.w3schools.com/dsa/dsa_algo_binarysearch.php)
  - [Binary Search Algorithm in 100 Seconds](https://www.youtube.com/watch?v=MFhxShGxHWc)

- **Binary Search**
  - Given a sorted array and a target, return the index of the target or -1 if not found. You repeatedly halve the search space by comparing the middle element to the target. This is…
  - [Binary Search](https://leetcode.com/problems/binary-search/)
  - [Binary Search | Leet code 704 | Theory explained + Python code](https://www.youtube.com/watch?v=B7lMQIcIyN4)
- **Search in Rotated Sorted Array**
  - A sorted array has been rotated at an unknown index. Find a target value in O(log n). At every step, one of the two halves must be sorted, and you can use that to decide which hal…
  - [Search in Rotated Sorted Array](https://leetcode.com/problems/search-in-rotated-sorted-array/)
  - [LeetCode 33. Search in Rotated Sorted Array](https://www.youtube.com/watch?v=QdVrY3stDD4)
  - [Search in Rotated Sorted Array](https://www.youtube.com/watch?v=4Ik1nCLjwcI)
- **Find Minimum in Rotated Sorted Array**
  - Given a rotated sorted array, find the minimum element in O(log n). The minimum is always at the rotation point, and you can locate it by checking which half is sorted and narrowi…
  - [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)
  - [LeetCode 153. Find Minimum in Rotated Sorted Array](https://www.youtube.com/watch?v=IzHR_U8Ly6c)
  - [Find Minimum in Rotated Sorted Array](https://www.youtube.com/watch?v=H2U24n4bcQQ)
- **Koko Eating Bananas**
  - Koko can eat at most k bananas per hour and must finish all piles within h hours. Find the minimum k. The answer lies in a range, and you can binary search on that range, checking…
  - [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)
  - [Koko Eating Bananas](https://www.youtube.com/watch?v=JGYXNpZaW2U)
  - [BS-12. Koko Eating Bananas](https://www.youtube.com/watch?v=qyfekrNni90)
- **Median of Two Sorted Arrays**
  - Given two sorted arrays, find the median of their combined elements in O(log(min(m, n))). You binary search on the smaller array to find a partition where all elements on the left…
  - [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)
  - [Median of Two Sorted Arrays Python Solution - LeetCode #4](https://www.youtube.com/watch?v=BhxyUWR_Efc)
  - [Median of Two Sorted Arrays](http://youtube.com/watch?v=eUvfNcHhi5o)
- **More Exercises**
  - Below you can find other popular questions covering Binary Search. Work through these once you are comfortable with the five above.
  - [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/)
  - [Time Based Key-Value Store](https://leetcode.com/problems/time-based-key-value-store/)
  - [Capacity to Ship Packages Within D Days](https://leetcode.com/problems/capacity-to-ship-packages-within-d-days/)
  - +2 more

## 8. Sliding Window

The sliding window pattern is used when you need to find an optimal subarray or substring that satisfies some constraint. Instead of checking every possible subarray from scratch, you maintain a window with two pointers and update the result incrementally as…

  - [Sliding Window Technique: A Comprehensive Guide](https://leetcode.com/discuss/post/3722472/sliding-window-technique-a-comprehensive-ix2k/)
  - [Sliding Window in 7 minutes | LeetCode Pattern](https://www.youtube.com/watch?v=y2d0VHdvfdc)

- **Best Time to Buy and Sell Stock**
  - Given an array of daily stock prices, find the maximum profit from one buy and one sell. You track the minimum price seen so far and the best profit achievable at each step using…
  - [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
  - [LeetCode Best Time to Buy and Sell Stock Solution](https://www.youtube.com/watch?v=3RHCb8LY-X4)
  - [Best Time to Buy and Sell Stock](https://www.youtube.com/watch?v=kJZrMGpyWpk)
- **Longest Substring Without Repeating Characters**
  - Find the length of the longest substring that contains no duplicate characters. You expand the right pointer and shrink the left pointer whenever a duplicate enters the window, us…
  - [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
  - [Longest Substring Without Repeating Characters](https://www.youtube.com/watch?v=FCbOzdHKW18)
  - [Longest Substring Without Repeating Characters](https://www.youtube.com/watch?v=V3lL9RaZKaA)
- **Minimum Window Substring**
  - Given strings s and t, find the smallest substring of s that contains all characters of t. You expand the right pointer until you have a valid window, then shrink from the left as…
  - [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)
  - [Leetcode - Minimum Window Substring (Python)](https://www.youtube.com/watch?v=CX6_L9GLldU)
  - [L12. Minimum Window Substring](https://www.youtube.com/watch?v=WJaij9ffOIY)
- **Longest Repeating Character Replacement**
  - Given a string and a number k, find the length of the longest substring where you can replace at most k characters to make all characters the same. You track the count of the most…
  - [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)
  - [LeetCode Longest Repeating Character Replacement Solution](https://www.youtube.com/watch?v=00FmUN1pkGE)
  - [Longest Repeating Character Replacement - Leetcode 424](https://www.youtube.com/watch?v=tkNWKvxI3mU)
- **Sliding Window Maximum**
  - Given an array and a window size k, return the maximum value in each window. A monotonic deque stores indices in decreasing order of value, so the front is always the current maxi…
  - [Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/)
  - [Sliding Window Maximum (LeetCode 239)](https://www.youtube.com/watch?v=WcTMo1SHV_s)
  - [Sliding Window Maximum: Efficient Solution](https://www.youtube.com/watch?v=5VjQD62gOYA)
- **More Exercises**
  - Below you can find other popular questions covering Sliding Window. Work through these once you are comfortable with the five above.
  - [Permutation in String](https://leetcode.com/problems/permutation-in-string/)
  - [Fruits into Baskets](https://leetcode.com/problems/fruit-into-baskets/)
  - [Minimum Size Subarray Sum](https://leetcode.com/problems/minimum-size-subarray-sum/)
  - +2 more

## 9. Linked List

Linked list problems test your ability to manipulate pointers directly, without the convenience of index-based access. The core techniques are the dummy node (to simplify edge cases at the head), the fast and slow pointer (to find midpoints and detect cycles)…

  - [Linked Lists vs Python Lists: When to Use Each](https://roadmap.sh/python/linked-list)
  - [DSA Linked Lists](https://www.w3schools.com/dsa/dsa_theory_linkedlists.php)
  - [Understanding Linked Lists: A Beginner’s Guide](https://medium.com/@ogundipe.eniola/understanding-linked-lists-a-beginners-guide-a7ca6aa6ee04)
  - [Learn Linked Lists in 13 minutes 🔗](https://www.youtube.com/watch?v=N6dOwBde7-M)

- **Reverse Linked List**
  - Given the head of a linked list, reverse it in place and return the new head. You iterate through the list, keeping track of the previous node, current node, and next node, rewiri…
  - [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)
  - [Linked Lists vs Python Lists: When to Use Each](https://roadmap.sh/python/linked-list)
  - [Reverse Linked List - Leetcode 206 - Linked Lists (Python)](https://www.youtube.com/watch?v=KRxeMng7fBU)
  - +1 more
- **Merge Two Sorted Lists**
  - Given the heads of two sorted linked lists, merge them into one sorted list by splicing nodes together without creating new ones. You compare the heads of both lists at each step…
  - [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)
  - [LeetCode 21: Merge Two Sorted Lists (Visualization)](https://www.youtube.com/watch?v=E5XXiY6QnAs)
  - [Merge Two Sorted Lists - Leetcode 21 - Linked Lists (Python)](https://www.youtube.com/watch?v=5Rec4JS9H5o)
- **Linked List Cycle**
  - Given the head of a linked list, determine if it contains a cycle. The fast and slow pointer technique has one pointer move one step at a time and the other move two steps at a ti…
  - [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)
  - [Linked Lists vs Python Lists: When to Use Each](https://roadmap.sh/python/linked-list)
  - [LeetCode Linked List Cycle Solution Explained - Java](https://www.youtube.com/watch?v=6OrZ4wAy4uE)
  - +1 more
- **Reorder List**
  - Given a linked list, reorder it so that nodes alternate from the front and back of the original list. You find the middle, reverse the second half, then merge the two halves. This…
  - [Reorder List](https://leetcode.com/problems/reorder-list/)
  - [LeetCode Reorder List Solution Explained - Java](https://www.youtube.com/watch?v=xRYPjDMSUFw)
  - [Reorder List (LeetCode 143) | Full Solution](https://www.youtube.com/watch?v=Pno7rUOZM-o)
- **Merge K Sorted Lists**
  - Given k sorted linked lists, merge them into one sorted list. The optimal approach uses a min-heap to always extract the smallest current node across all lists. This problem conne…
  - [Merge K Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)
  - [Merge K Sorted Linked Lists - Leetcode 23 - Heaps (Python)](https://www.youtube.com/watch?v=RyrVWP76lVo)
  - [Merge K Sorted Arrays - Min Heap Algorithm](https://www.youtube.com/watch?v=ptYUCjfNhJY)
- **More Exercises**
  - Below you can find other popular questions covering Linked List. Work through these once you are comfortable with the five above.
  - [Remove Nth Node From End of List](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
  - [Copy List With Random Pointer](https://leetcode.com/problems/copy-list-with-random-pointer/)
  - [Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)
  - +2 more

## 10. Trees

Trees are the data structure where recursion becomes natural. Most tree problems follow DFS, going deep before backtracking, or BFS, processing level by level. DFS is usually recursive and suits path-based problems, while BFS uses a queue and suits level-base…

  - [Trees DSA](https://www.w3schools.com/dsa/dsa_theory_trees.php)
  - [Segment Tree (cp-algorithms)](https://cp-algorithms.com/data_structures/segment_tree.html)
  - [Fenwick Tree / BIT (cp-algorithms)](https://cp-algorithms.com/data_structures/fenwick.html)
  - [Tree data structures in 2 minutes 🌳](https://www.youtube.com/watch?v=Etpc_-br5rI&t=1s)

- **Binary Tree Level Order Traversal**
  - Given a binary tree, return its node values level by level. You use a queue to process all nodes at one level before moving to the next, collecting each level into its own list. T…
  - [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)
  - [Binary Tree Level Order Traversal | Live Coding with Explanation](https://www.youtube.com/watch?v=vQrggrFMyp8)
  - [Binary Tree Level Order Traversal (BFS)](http://youtube.com/watch?v=2_tm34ZtYT4)
- **Maximum Depth of Binary Tree**
  - Given a binary tree, return its maximum depth, meaning the number of nodes along the longest root-to-leaf path. You recursively compute the depth of left and right subtrees and re…
  - [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)
  - [LeetCode 104: Maximum Depth of Binary Tree | Recursive DFS](https://www.youtube.com/watch?v=p-eMCRpvbIY)
  - [Maximum Depth of Binary Tree - Leetcode 104 - Trees (Python)](https://www.youtube.com/watch?v=ScvTcU2Aifs)
- **Lowest Common Ancestor of a BST**
  - Given a BST and two nodes, find their lowest common ancestor. Because it is a BST, you can use the values to decide whether to go left, right, or stop: the ancestor is where the t…
  - [Lowest Common Ancestor of a BST](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/)
  - [LOWEST COMMON ANCESTOR OF A BINARY TREE I](https://www.youtube.com/watch?v=WO1tfq2sbsI)
  - [Lowest Common Ancestor of a Binary Search Tree](https://www.youtube.com/watch?v=r6AXIfdi9oQ)
- **Binary Tree Maximum Path Sum**
  - Given a binary tree where nodes can have negative values, find the maximum sum of any path between any two nodes. At each node you decide whether to extend either child's path or…
  - [Binary Tree Maximum Path Sum](https://leetcode.com/problems/binary-tree-maximum-path-sum/)
  - [Binary Tree Maximum Path Sum - LeetCode 124 - Python](https://www.youtube.com/watch?v=cfn-G-7vVlo)
  - [LeetCode 124. Binary Tree Maximum Path Sum](https://www.youtube.com/watch?v=mOdetMWwtoI)
- **Serialize and Deserialize Binary Tree**
  - Design an algorithm to convert a binary tree to a string and reconstruct it exactly from that string. One approach uses BFS level-order, encoding null pointers explicitly so the s…
  - [Serialize and Deserialize Binary Tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)
  - [Serialize and Deserialize a Binary Tree](https://www.youtube.com/watch?v=Q9DrSCqg1rw)
- **More Exercises**
  - Below you can find other popular questions covering Trees. Work through these once you are comfortable with the five above.
  - [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)
  - [Diameter of Binary Tree](https://leetcode.com/problems/diameter-of-binary-tree/)
  - [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)
  - +2 more

## 11. Heaps and Priority Queue

A heap is the right data structure when you repeatedly need the largest or smallest element from a changing collection. The problems in this stage cover three heap patterns: top-k elements (maintain a heap of size k), two heaps (split a dataset into two halve…

  - [Priority Queue](https://www.programiz.com/dsa/priority-queue)
  - [Learn Priority Queue data structures in 5 minutes 🥇](https://www.youtube.com/watch?v=7z_HXFZqXqc)
  - [Heaps in 3 minutes — Intro](https://www.youtube.com/watch?v=0wPlzMU-k00)

- **Kth Largest Element in an Array**
  - Given an unsorted array and an integer k, return the kth largest element. You can use a min-heap of size k: iterate through the array, push each element, and pop when the heap exc…
  - [Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/)
  - [Kth Largest Element in an Array](https://www.youtube.com/watch?v=dXV83KXt7KA)
  - [Kth Largest Element in an Array - Heaps (Python)](https://www.youtube.com/watch?v=ZmGk7h8KZLs)
- **K Closest Points to Origin**
  - Given a list of points, return the k closest to the origin. A max-heap of size k keeps the k smallest distances seen so far, ejecting any point farther than the current kth closes…
  - [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/)
  - [K Closest Points to Origin | Leetcode #973](https://www.youtube.com/watch?v=VORIA407dB4)
  - [K Closest Points to Origin - Leetcode 973 - Heaps (Python)](https://www.youtube.com/watch?v=IGRUukbD6p8)
- **Task Scheduler**
  - Given a list of tasks and a cooldown n, find the minimum time needed to finish all tasks, with the constraint that the same task must wait n intervals between executions. A greedy…
  - [Task Scheduler](https://leetcode.com/problems/task-scheduler/)
  - [LeetCode 621. Task Scheduler (Algorithm Explained)](https://www.youtube.com/watch?v=eGf-26OTI-A)
  - [Task Scheduler - LeetCode 621 - Python](https://www.youtube.com/watch?v=CHlCkJadQ7o)
- **Find Median from Data Stream**
  - Design a data structure that supports adding numbers one by one and returning the median at any point. You maintain two heaps: a max-heap for the lower half and a min-heap for the…
  - [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/)
  - [Find Median from Data Stream: Real-Time Median with Heaps](https://www.youtube.com/watch?v=SdURPlHqc1g)
- **Merge K Sorted Lists**
  - Given k sorted linked lists, merge them into one sorted list using a min-heap. You insert the head of each list into the heap, then repeatedly extract the minimum and push the nex…
  - [Merge K Sorted Lists](https://leetcode.com/problems/merge-k-sorted-lists/)
  - [Merge K Sorted Arrays - Min Heap Algorithm](https://www.youtube.com/watch?v=ptYUCjfNhJY)
  - [Merge K Sorted Linked Lists - Leetcode 23 - Heaps (Python)](https://www.youtube.com/watch?v=RyrVWP76lVo)
- **More Exercises**
  - Below you can find other popular questions covering Heap and Priority Queue. Work through these once you are comfortable with the five above.
  - [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)
  - [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/)
  - [Design Twitter](https://leetcode.com/problems/design-twitter/)
  - +2 more

## 12. Backtracking

Backtracking is a systematic way to explore all possible solutions by making a choice, recursing, and undoing the choice when you backtrack. It is the right tool for problems that ask for all combinations, all permutations, all subsets, or any valid configura…

  - [Backtracking Overview](https://www.hellointerview.com/learn/code/backtracking/overview)
  - [Backtracking Algorithm in 120 Seconds](https://www.youtube.com/watch?v=RtpJOGvfo7E)
  - [Introduction to Backtracking - Brute Force Approach](https://www.youtube.com/watch?v=DKCbsiDBN6c)

- **Subsets**
  - Given an array of unique integers, return all possible subsets, including the empty set. You use backtracking to make a binary decision at each element: include it or skip it, bui…
  - [Subsets](https://leetcode.com/problems/subsets/)
  - [Subsets (LeetCode 78) | Full solution with backtracking examples](https://www.youtube.com/watch?v=3tpjp5h3M6Y)
  - [Subsets - Leetcode 78 - Recursive Backtracking (Python)](https://www.youtube.com/watch?v=UP3dOYJa05s)
- **Combination Sum**
  - Given an array of distinct integers and a target, return all unique combinations that sum to the target, where each number can be used unlimited times. You use backtracking, and a…
  - [Combination Sum](https://leetcode.com/problems/combination-sum/)
  - [LEETCODE 39 COMBINATION SUM](https://www.youtube.com/watch?v=uaqDhPGR4ow)
  - [Combination Sum - Leetcode 39 - Recursive Backtracking](https://www.youtube.com/watch?v=utBw5FbYswk)
- **Permutations**
  - Given an array of distinct integers, return all possible orderings. Unlike subsets, order matters here, so at each step you pick any unused element and continue recursively. This…
  - [Permutations](https://leetcode.com/problems/permutations/)
  - [Permutations (LeetCode 46) | Full solution with backtracking examples](https://www.youtube.com/watch?v=H232aocj7bQ)
  - [Permutations - Leetcode 46 - Recursive Backtracking (Python)](https://www.youtube.com/watch?v=gFm1lEfnzUQ)
- **Word Search**
  - Given a 2D grid of characters and a word, determine if the word exists in the grid by following adjacent cells. You do DFS from each cell that matches the first character, marking…
  - [Word Search](https://leetcode.com/problems/word-search/)
  - [LeetCode Word Search Solution Explained - Java](https://www.youtube.com/watch?v=m9TrOL1ETxI)
  - [Word Search - Leetcode 79 - Recursive Backtracking (Python)](https://www.youtube.com/watch?v=Sn2DqF-S2h8)
- **N-Queens**
  - Place n queens on an n by n chessboard so that no two queens attack each other, and return all valid configurations. You place queens row by row and use sets to track which column…
  - [N-Queens](https://leetcode.com/problems/n-queens/)
  - [The N Queens Problem using Backtracking/Recursion](https://www.youtube.com/watch?v=wGbuCyNpxIg)
- **More Exercises**
  - Below you can find other popular questions covering Backtracking. Work through these once you are comfortable with the five above.
  - [Subsets II](https://leetcode.com/problems/subsets-ii/)
  - [Combination Sum II](https://leetcode.com/problems/combination-sum-ii/)
  - [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/)
  - +2 more

## 13. Tries

A trie is a tree structure built from the characters of strings, where each path from the root to a marked node spells out a word. It is the right data structure when you need fast prefix lookups across a large set of strings. A hash map can check if a whole…

  - [Trying to Understand Tries](https://medium.com/basecs/trying-to-understand-tries-3ec6bede0014)
  - [Data Structures: Tries](https://www.youtube.com/watch?v=zIjfhVPRZCg)

- **Implement Trie**
  - Build a trie data structure that supports inserting a word, searching for an exact word, and checking if any word starts with a given prefix. Each node stores a map of child chara…
  - [Implement Trie](https://leetcode.com/problems/implement-trie-prefix-tree/)
  - [Implement Trie (Prefix Tree) - LeetCode 202 - Python](https://www.youtube.com/watch?v=1YmGVaGb-Gc)
  - [Implement Trie (Prefix Tree) - Trees (Python)](https://www.youtube.com/watch?v=8mhw5WT2x0U)
- **Design Add and Search Words Data Structure**
  - Build a data structure that supports adding words and searching for words where a dot can match any letter. Exact characters navigate the trie normally, while a dot triggers DFS a…
  - [Design Add and Search Words](https://leetcode.com/problems/design-add-and-search-words-data-structure/)
  - [Design Add And Search Word Data Structure](https://www.youtube.com/watch?v=zDyoxl29yns)
  - [Design Add and Search Words Data Structure | Made Easy](https://www.youtube.com/watch?v=wyUO7Oq9uS4)
- **Word Search II**
  - Given a board of characters and a list of words, return all words that exist in the board. You build a trie from the word list and do DFS from each cell, pruning paths that do not…
  - [Word Search II](https://leetcode.com/problems/word-search-ii/)
  - [\[Java\] Leetcode 212. Word Search II \[Backtracking #12\]](https://www.youtube.com/watch?v=IryjR5DteW4)
  - [Word Search II | DFS + Map | DFS + TRIE | Leetcode #212](https://www.youtube.com/watch?v=EmvsBM7o-5k)
- **Longest Common Prefix**
  - Given an array of strings, find the longest common prefix among all of them. One approach inserts all strings into a trie and traverses down as long as each node has exactly one c…
  - [Longest Common Prefix](https://leetcode.com/problems/longest-common-prefix/)
  - [Longest Common Prefix - Leetcode 14 - Arrays & Strings (Python)](https://www.youtube.com/watch?v=8C6F8_nM0qs)
  - [LeetCode 14. Longest Common Prefix Solution Explained - Java](https://www.youtube.com/watch?v=bl8ue-dTxgs)
- **Replace Words**
  - Given a dictionary of root words and a sentence, replace each word in the sentence with its shortest matching root from the dictionary. You insert all roots into a trie, then for…
  - [Replace Words](https://leetcode.com/problems/replace-words/)
  - [Leetcode 648 Replace Words](https://www.youtube.com/watch?v=5liJnc8iNeY)
  - [✅ Replace Words - LeetCode 648 - Strings - Tries - Explained in Detail - Interview Solution](https://www.youtube.com/watch?v=HdQeNCwE2tU)
- **More Exercises**
  - Below you can find other popular questions covering Tries. Work through these once you are comfortable with the five above.
  - [Extra Characters in a String](https://leetcode.com/problems/extra-characters-in-a-string/)
  - [Sum of Prefix Scores of Strings](https://leetcode.com/problems/sum-of-prefix-scores-of-strings/)
  - [Palindrome Pairs](https://leetcode.com/problems/palindrome-pairs/)
  - +2 more

## 14. Graphs

Graphs generalize trees by allowing arbitrary connections and cycles. The two core traversal techniques, DFS and BFS, work on graphs the same way they do on trees, but you must now track visited nodes explicitly to avoid infinite loops. This stage covers the…

  - [Graphs DSA](https://www.w3schools.com/dsa/dsa_theory_graphs.php)
  - [Learn Graphs in 5 minutes 🌐](https://www.youtube.com/watch?v=-VgHk7UMPP4)

- **Number of Islands**
  - Given a 2D grid of land and water cells, count the number of islands. You do DFS from each unvisited land cell, marking the entire connected landmass as visited before moving on.…
  - [Number of Islands](https://leetcode.com/problems/number-of-islands/)
  - [Number of Islands (LeetCode 200) | Full solution](https://www.youtube.com/watch?v=ZgCZfXPo3hI)
  - [Number of Islands - Leetcode 200 - Graphs (Python)](https://www.youtube.com/watch?v=gCswsDauXPc)
- **Clone Graph**
  - Given a connected undirected graph, return a deep copy of it. You use DFS or BFS and a hash map to track which nodes have already been cloned, so you do not create duplicate copie…
  - [Clone Graph](https://leetcode.com/problems/clone-graph/)
  - [Clone Graph - LeetCode 133 - Python](https://www.youtube.com/watch?v=2Qzj0t8nrCk)
  - [Clone Graph - Leetcode 133 - Graphs (Python)](https://www.youtube.com/watch?v=wWE7YzuBBkE)
- **Pacific Atlantic Water Flow**
  - Given a matrix of heights, find all cells from which water can flow to both the Pacific and Atlantic oceans. You reverse the problem: do BFS inward from each ocean's border, marki…
  - [Pacific Atlantic Water Flow](https://leetcode.com/problems/pacific-atlantic-water-flow/)
  - [Pacific Atlantic Water Flow - Leetcode 417 - Graphs (Python)](https://www.youtube.com/watch?v=pDvvDvgHUKE)
  - [\[Java\] Leetcode 417. Pacific Atlantic Water Flow \[Search #4\]](https://www.youtube.com/watch?v=ZQp1oGp1y6s)
- **Course Schedule**
  - Given a list of courses and prerequisites, determine if it is possible to finish all courses. This is a cycle detection problem in a directed graph: if any cycle exists, the sched…
  - [Course Schedule](https://leetcode.com/problems/course-schedule/)
  - [LeetCode 207: Course Schedule | Topological Sort](https://www.youtube.com/watch?v=EUDwWbvtB_Q)
  - [Course Schedule (Detecting Cycles in a Graph)](https://www.youtube.com/watch?v=nz5V5pOiT8w)
- **Word Ladder**
  - Given a start word and an end word, find the shortest transformation sequence where each step changes exactly one letter and every intermediate word must exist in a given word lis…
  - [Word Ladder](https://leetcode.com/problems/word-ladder/)
  - [Word Ladder (LeetCode 127) | Interview Essential](https://www.youtube.com/watch?v=kFKcWYCUpBg)
  - [Word Ladder | Leetcode #127](https://www.youtube.com/watch?v=ZVJ3asMoZ18)
- **More Exercises**
  - Below you can find other popular questions covering Graphs. Work through these once you are comfortable with the five above.
  - [Max Area of Island](https://leetcode.com/problems/max-area-of-island/)
  - [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)
  - [Course Schedule II](https://leetcode.com/problems/course-schedule-ii/)
  - +2 more

## 15. Advanced Graphs

Advanced graph problems involve weighted edges, which require more sophisticated algorithms than simple BFS or DFS. Dijkstra's algorithm finds the shortest path in a weighted graph using a min-heap. Prim's and Kruskal's algorithms find the minimum spanning tr…

- **Network Delay Time**
  - Given a network of nodes and weighted directed edges, find the time it takes for a signal to reach all nodes from a source. This is Dijkstra's algorithm: you use a min-heap to alw…
  - [Network Delay Time](https://leetcode.com/problems/network-delay-time/)
  - [Network Delay Time (Djikstra's Algorithm)](https://www.youtube.com/watch?v=Bp7STMWMMQw)
  - [Network Delay Time | Leetcode #743](https://www.youtube.com/watch?v=YHx6r9pM5e0)
- **Min Cost to Connect All Points**
  - Given a list of points, find the minimum cost to connect all of them, where cost is the Manhattan distance between two points. This is a minimum spanning tree problem solvable wit…
  - [Min Cost to Connect All Points](https://leetcode.com/problems/min-cost-to-connect-all-points/)
  - [Min Cost to Connect All Points | Prim's Algorithm |](https://www.youtube.com/watch?v=hsr7KolYDH0)
  - [Min Cost to Connect All Points (Prim's Algorithm to Create MST)](https://www.youtube.com/watch?v=8VPIrqwQ8sQ)
- **Cheapest Flights Within K Stops**
  - Given a graph of flights with prices, find the cheapest route from source to destination using at most k stops. This is a modified Dijkstra or Bellman-Ford problem where the const…
  - [Cheapest Flights Within K Stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/)
  - [LeetCode 787. Cheapest Flights Within K Stops](https://www.youtube.com/watch?v=vWgoPTvQ3Rw)
  - [Leetcode - Cheapest Flights Within K Stops (Python)](https://www.youtube.com/watch?v=Jbb9qNIAyg0)
- **Swim in Rising Water**
  - Given a grid where each cell has a height, find the earliest time t such that you can travel from top-left to bottom-right, moving only through cells with height at most t. You bi…
  - [Swim in Rising Water](https://leetcode.com/problems/swim-in-rising-water/)
  - [Leetcode - Swim in Rising Water (Python)](https://www.youtube.com/watch?v=QJuzj-Gm-IM)
  - [Swim in Rising Water | Different Ways To Think](https://www.youtube.com/watch?v=9WYhuzn8hd8)
- **Reconstruct Itinerary**
  - Given a list of airline tickets, reconstruct the itinerary in lexical order starting from JFK, using all tickets exactly once. You use DFS with a sorted adjacency list and add nod…
  - [Reconstruct Itinerary](https://leetcode.com/problems/reconstruct-itinerary/)
  - [Reconstruct Itinerary | Leetcode #332](https://www.youtube.com/watch?v=WYqsg5dziaQ)
  - [Leetcode - Reconstruct Itinerary (Python)](https://www.youtube.com/watch?v=iHhNWam4BSM)
- **More Exercises**
  - Below you can find other popular questions covering Advanced Graphs. Work through these once you are comfortable with the five above.
  - [Alien Dictionary](https://leetcode.com/problems/alien-dictionary/)
  - [Path with Maximum Probability](https://leetcode.com/problems/path-with-maximum-probability/)
  - [Find the City With the Smallest Number of Neighbors at a Threshold Distance](https://leetcode.com/problems/find-the-city-with-the-smallest-number-of-neighbors-at-a-threshold-distance/)
  - +2 more

## 16. 1-D Dynamic Programming

Dynamic programming is the technique of breaking a problem into overlapping subproblems, solving each once, and storing the result to avoid recomputation. In one-dimensional DP, each state depends only on a fixed number of previous states, so the solution bui…

  - [1-D Dynamic Programming Problem](https://www.scaler.com/topics/data-structures/1-d-dynamic-programming-problem/)
  - [5 Simple Steps for Solving Dynamic Programming Problems](https://www.youtube.com/watch?v=aPQY__2H3tE)

- **Climbing Stairs**
  - You can climb one or two steps at a time. Find the number of distinct ways to reach the top of n stairs. The number of ways to reach step n is the sum of ways to reach n-1 and n-2…
  - [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)
  - [Climbing Stairs - Leetcode 70 - Dynamic Programming (Python)](https://www.youtube.com/watch?v=I-R1XsECJu8)
  - [Climbing Stairs - LeetCode 70 - JavaScript](https://www.youtube.com/watch?v=Ifek5h5VqJw)
- **House Robber**
  - You are a robber planning to steal from houses in a row. You cannot rob two adjacent houses. Find the maximum amount you can steal. At each house you choose to rob it and skip the…
  - [House Robber](https://leetcode.com/problems/house-robber/)
  - [House Robber - LeetCode 198 - Python](https://www.youtube.com/watch?v=r-ib63mhrNM)
  - [House Robber - Leetcode 198 - Dynamic Programming (Python)](https://www.youtube.com/watch?v=kIII1uT6F8Y)
- **Coin Change**
  - Given coin denominations and a target amount, find the minimum number of coins needed. You build a DP table where each amount stores the fewest coins to make it, using each coin t…
  - [Coin Change](https://leetcode.com/problems/coin-change/)
  - [Coin Change Problem | Minimum Number Of Coins Needed](https://www.youtube.com/watch?v=KnWorqyDSLA)
  - [Coin Change - LeetCode 322 - Python - Visually Explained](https://www.youtube.com/watch?v=Z6fauIHQiUk)
- **Longest Increasing Subsequence**
  - Given an array, find the length of the longest strictly increasing subsequence. For each element, you check all previous elements that are smaller and extend the best subsequence…
  - [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)
  - [Longest Increasing Subsequence - Leetcode 300](https://www.youtube.com/watch?v=MrPa5EFcDCU)
  - [Longest Increasing Subsequence Problem Explained](https://www.youtube.com/watch?v=iQP5XFeXiMQ)
- **Word Break**
  - Given a string and a dictionary of words, determine if the string can be segmented into a sequence of dictionary words. You use DP where each position stores whether the substring…
  - [Word Break](https://leetcode.com/problems/word-break/)
  - [Word Break (LeetCode 139)](https://www.youtube.com/watch?v=hK6Git1o42c)
  - [Word Break - LeetCode 139 - Python](https://www.youtube.com/watch?v=TK9pptFzH-A)
- **More Exercises**
  - Below you can find other popular questions covering 1-D Dynamic Programming. Work through these once you are comfortable with the five above.
  - [House Robber II](https://leetcode.com/problems/house-robber-ii/)
  - [Decode Ways](https://leetcode.com/problems/decode-ways/)
  - [Longest Palindromic Substring](https://leetcode.com/problems/longest-palindromic-substring/)
  - +2 more

## 17. 2-D Dynamic Programming

Two-dimensional DP extends the same ideas to problems where the state depends on two variables simultaneously, typically two indices into two sequences or two dimensions of a grid. The table is now a matrix, and each cell is filled based on cells above it, to…

  - [Learn Dynamic Programming with Animations – Full Course for Beginners](https://www.youtube.com/watch?v=66hDgWottdA)
  - [Dynamic Programming 2D - Full Course - Python](https://www.youtube.com/watch?v=qMky6D6YtXU)

- **Unique Paths**
  - A robot starts at the top-left of an m by n grid and can only move right or down. Find the number of unique paths to the bottom-right. Each cell's count is the sum of the cell abo…
  - [Unique Paths](https://leetcode.com/problems/unique-paths/)
  - [Unique Paths - Leetcode 62 - Dynamic Programming (Python)](https://www.youtube.com/watch?v=3ZFvBlynmls)
  - [Unique Paths (LeetCode 62)](https://www.youtube.com/watch?v=Ee-rJmkwaTM)
- **Longest Common Subsequence**
  - Given two strings, find the length of their longest common subsequence. If characters match, you extend the LCS from the diagonal; otherwise you take the best from dropping one ch…
  - [Longest Common Subsequence](https://leetcode.com/problems/longest-common-subsequence/)
  - [Longest Common Subsequence (LeetCode 1143)](https://www.youtube.com/watch?v=e9tUPwZZSBI)
  - [Longest Common Subsequence Problem Visually Explained](https://www.youtube.com/watch?v=4ClOkX0SWW4)
- **Edit Distance**
  - Given two strings, find the minimum number of insertions, deletions, or replacements to transform one into the other. A 2D DP table tracks the cost to convert each prefix of one s…
  - [Edit Distance](https://leetcode.com/problems/edit-distance/)
  - [Edit Distance (LeetCode 72) | Full step by step solution](https://www.youtube.com/watch?v=HwDXH35lr0o)
  - [Edit Distance - LeetCode 72 - Python - Visually Explained](https://www.youtube.com/watch?v=c3KYnQ-VEhs)
- **Burst Balloons**
  - Given an array of balloons with values, burst all of them to maximize coins, where bursting a balloon gives coins equal to the product of itself and its neighbors. You use interva…
  - [Burst Balloons](https://leetcode.com/problems/burst-balloons/)
  - [Minimum Number of Arrows to Burst Balloons](https://www.youtube.com/watch?v=lPmkKnvNPrw)
  - [Understand LeetCode 312. Burst Balloons in 6 minutes](https://www.youtube.com/watch?v=o3-PUPXiVfI)
- **Regular Expression Matching**
  - Given a string and a pattern with dot and star wildcards, determine if the pattern matches the entire string. A 2D DP table tracks whether each prefix of the string matches each p…
  - [Regular Expression Matching](https://leetcode.com/problems/regular-expression-matching/)
  - [Regular Expression Matching Python Solution - LeetCode #10](https://www.youtube.com/watch?v=ZNI_yXaGlxY)
  - [Regular Expression Matching | Brute Force | Optimal](https://www.youtube.com/watch?v=3vbBrl-LeDc)
- **More Exercises**
  - Below you can find other popular questions covering 2-D Dynamic Programming. Work through these once you are comfortable with the five above.
  - [Best Time to Buy and Sell Stock with Cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)
  - [Coin Change II](https://leetcode.com/problems/coin-change-ii/)
  - [Target Sum](https://leetcode.com/problems/target-sum/)
  - +2 more

## 18. Greedy

Greedy algorithms make the locally optimal choice at each step and never revisit decisions. They are faster and simpler than DP when they work, but proving that a greedy choice leads to a globally optimal solution is not always obvious. The problems in this s…

  - [DSA Greedy Algorithms](https://www.w3schools.com/dsa/dsa_ref_greedy.php)
  - [Greedy Algorithms Tutorial – Solve Coding Challenges](https://www.youtube.com/watch?v=bC7o8P_Ste4)

- **Jump Game**
  - Given an array where each element is the maximum jump length from that position, determine if you can reach the last index. You track the furthest position reachable so far and up…
  - [Jump Game](https://leetcode.com/problems/jump-game/)
  - [LeetCode 55. Jump Game (Algorithm Explained)](https://www.youtube.com/watch?v=Zb4eRjuPHbM)
  - [Jump Game (LeetCode 55) | Full solution](https://www.youtube.com/watch?v=Gtugy3mRV-A)
- **Jump Game II**
  - Given the same setup, find the minimum number of jumps to reach the last index. You greedily track the end of the current jump range and the furthest you can reach within it, incr…
  - [Jump Game II](https://leetcode.com/problems/jump-game-ii/)
  - [PASS the coding interview | #45 Jump Game II (Leetcode)](https://www.youtube.com/watch?v=G8isnm2OylM)
  - [Jump Game II - Leetcode 45 - Recursive Backtracking (Python)](https://www.youtube.com/watch?v=CsDI-yQuGeM)
- **Gas Station**
  - Given gas amounts and costs at each station on a circular route, find the starting station from which you can complete the circuit. If total gas is at least total cost, a solution…
  - [Gas Station](https://leetcode.com/problems/gas-station/)
  - [L82. Gas Station | Greedy Approach | Leetcode 134](https://www.youtube.com/watch?v=SmTow5Ht4iU)
  - [LeetCode 134 | Gas Station Problem Visually Explained](https://www.youtube.com/watch?v=9h-2YiTNam4)
- **Partition Labels**
  - Given a string, partition it into as many parts as possible so that each letter appears in at most one part. You find the last occurrence of each character first, then greedily ex…
  - [Partition Labels](https://leetcode.com/problems/partition-labels/)
  - [Partition Labels (LeetCode 763) | Solution with animations](https://www.youtube.com/watch?v=aUVEMnlcw4E)
  - [LeetCode 763. Partition Labels (Solution Explained)](https://www.youtube.com/watch?v=5NCjHqx2v-k)
- **Non-overlapping Intervals**
  - Given a list of intervals, find the minimum number of intervals to remove so that the rest do not overlap. You sort by end time and greedily keep every interval that does not conf…
  - [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)
  - [Non-overlapping Intervals - LeetCode 435 - Python](https://www.youtube.com/watch?v=2LUQ6tBdGxo)
  - [Non-overlapping Intervals (LeetCode 435)](https://www.youtube.com/watch?v=XsrJgwGlRoc)
- **More Exercises**
  - Below you can find other popular questions covering Greedy. Work through these once you are comfortable with the five above.
  - [Hand of Straights](https://leetcode.com/problems/hand-of-straights/)
  - [Merge Triplets to Form Target Triplet](https://leetcode.com/problems/merge-triplets-to-form-a-target-triplet/)
  - [Valid Parenthesis String](https://leetcode.com/problems/valid-parenthesis-string/)
  - +2 more

## 19. Intervals

Interval problems appear frequently in scheduling, calendar, and range-based questions. The dominant technique is sorting by start or end time, which turns an otherwise quadratic overlap-checking problem into a linear scan. Once sorted, you can merge overlaps…

  - [DSA Fundamentals: Intervals - From Theory to LeetCode Practice](https://www.jaykye.dev/blog/dsa-intervals-fundamentals)

- **Merge Intervals**
  - Given a list of intervals, merge all overlapping ones. You sort by start time and iterate, extending the current interval when the next one overlaps, or starting a new one when it…
  - [Merge Intervals](https://leetcode.com/problems/merge-intervals/https://leetcode.com/problems/merge-intervals/)
  - [Merge Intervals - Leetcode 56 - Arrays & Strings (Python)](https://www.youtube.com/watch?v=HCbKvBOlMVI)
  - [Leetcode - Merge Intervals (Python)](https://www.youtube.com/watch?v=iT9_MU2L3H0)
- **Insert Interval**
  - Given a sorted list of non-overlapping intervals and a new interval, insert it and merge any overlaps. You add all intervals that end before the new one starts, merge all that ove…
  - [Insert Interval](https://leetcode.com/problems/insert-interval/)
  - [Insert Interval - LeetCode 57 - Python](https://www.youtube.com/watch?v=bx261hofOyk)
  - [Insert Interval (LeetCode 57) Full solution with different scenarios](https://www.youtube.com/watch?v=wCBtjZxw1xY)
- **Non-overlapping Intervals**
  - Given a list of intervals, find the minimum number to remove so that no two intervals overlap. Sorting by end time and greedily keeping non-conflicting intervals gives the maximum…
  - [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)
  - [Non-overlapping Intervals (LeetCode 435)](https://www.youtube.com/watch?v=XsrJgwGlRoc)
  - [Non-overlapping Intervals - LeetCode 435](https://www.youtube.com/watch?v=2LUQ6tBdGxo)
- **Meeting Rooms**
  - Given a list of meeting time intervals, determine if a person can attend all of them. You sort by start time and check if any meeting starts before the previous one ends. This is…
  - [Meeting Rooms](https://leetcode.com/problems/meeting-rooms/)
  - [Meeting Rooms - LeetCode 252 Python](https://www.youtube.com/watch?v=XI9L0HDl-No)
  - [Leetcode Premium - Intervals Interview Question](https://www.youtube.com/watch?v=5nqLIwo0oC0)
- **Minimum Interval to Include Each Query**
  - Given a list of intervals and queries, for each query find the length of the smallest interval that contains it. You sort both intervals and queries, use a min-heap keyed by inter…
  - [Minimum Interval to Include Each Query](https://leetcode.com/problems/minimum-interval-to-include-each-query/)
  - [Minimum Interval to Include Each Query: 1851](https://www.youtube.com/watch?v=FZtDTYzVUhU)
- **More Exercises**
  - Below you can find other popular questions covering Intervals. Work through these once you are comfortable with the five above.
  - [Meeting Rooms II](https://leetcode.com/problems/meeting-rooms-ii/)
  - [Employee Free Time](https://leetcode.com/problems/employee-free-time/)
  - [Car Pooling](https://leetcode.com/problems/car-pooling/)
  - +2 more

## 20. Bit Manipulation

Bit manipulation uses the binary representation of integers directly through bitwise operators: AND, OR, XOR, and shifts. It is useful for problems involving pairs, uniqueness, flags, or any situation where you need to extract or toggle individual bits. XOR i…

  - [Bit manipulation](https://cp-algorithms.com/algebra/bit-manipulation.html)
  - [Algorithms: Bit Manipulation](https://www.youtube.com/watch?v=NLKQEOgBAnw)
  - [Bitwise Operators and WHY we use them](https://www.youtube.com/watch?v=igIjGxF2J-w)

- **Single Number**
  - Given an array where every element appears twice except one, find the element that appears only once. XOR of a number with itself is zero, and XOR of a number with zero is the num…
  - [Single Number](https://leetcode.com/problems/single-number/)
  - [Single Number - LeetCode 136 - Python #leetcode](https://www.youtube.com/watch?v=JnM0SQGlLY4)
  - [Single Number - Leetcode 136 - Bit Manipulation (Python)](https://www.youtube.com/watch?v=mriHA5vEh0A)
- **Number of 1 Bits**
  - Given a 32-bit integer, count how many bits are set to 1. You can check the last bit with a bitwise AND and shift right repeatedly, or use the trick n & (n-1) which clears the low…
  - [Number of 1 Bits](https://leetcode.com/problems/number-of-1-bits/)
  - [Number of 1 Bits | Live Coding with Explanation | Leetcode - 191](https://www.youtube.com/watch?v=wLHhAHkID9M)
  - [Number of 1 Bits - Leetcode 191 - Bit Manipulation (Python)](https://www.youtube.com/watch?v=1JfdvPk-iHg)
- **Counting Bits**
  - Given an integer n, return an array where each element is the number of 1 bits in its binary representation from 0 to n. You can use DP: the number of bits in i equals one plus th…
  - [Counting Bits](https://leetcode.com/problems/counting-bits/)
  - [Counting Bits - LeetCode 338 - Python](https://www.youtube.com/watch?v=AACAzLKE9MI)
  - [Counting Bits | Leetcode #338](https://www.youtube.com/watch?v=awxaRgUB4Kw)
- **Reverse Bits**
  - Given a 32-bit unsigned integer, reverse its bits. You build the result bit by bit by extracting the last bit from the input and shifting it into the result. This problem teaches…
  - [Reverse Bits](https://leetcode.com/problems/reverse-bits/)
  - [Reverse Bits - LeetCode 190 - Python](https://www.youtube.com/watch?v=PywybHkTtPo)
  - [Reverse Bits | Leetcode 190 | Easy](https://www.youtube.com/watch?v=-5z9dimxxmI)
- **Sum of Two Integers**
  - Calculate the sum of two integers without using the plus or minus operators. XOR gives the sum without carries, and AND shifted left gives the carries. You repeat until there are…
  - [Sum of Two Integers](https://leetcode.com/problems/sum-of-two-integers/)
  - [Sum of Two Integers - LeetCode 371 - Python](https://www.youtube.com/watch?v=MmIx_NrCkGI)
  - [Google Interview Question - Sum of Two Integers - LeetCode 371](https://www.youtube.com/watch?v=6vETcY7qfEo)
- **More Exercises**
  - Below you can find other popular questions covering Bit Manipulation. Work through these once you are comfortable with the five above.
  - [Missing Number](https://leetcode.com/problems/missing-number/)
  - [Reverse Integer](https://leetcode.com/problems/reverse-integer/)
  - [Power of Two](https://leetcode.com/problems/power-of-two/)
  - +2 more

## 21. Math and Geometry

Math and geometry problems test your ability to translate a visual or numerical pattern into clean algorithmic logic. Many of these problems have elegant solutions that depend on a single mathematical observation, such as the structure of matrix rotation or t…

  - [Basic Geometry](https://cp-algorithms.com/geometry/basic-geometry.html)

- **Rotate Image**
  - Given an n by n matrix, rotate it 90 degrees clockwise in place. You first transpose the matrix (swap across the diagonal), then reverse each row. This problem teaches you that co…
  - [Rotate Image](https://leetcode.com/problems/rotate-image/)
  - [Rotate Image (Leetcode 48) | Full solution](https://www.youtube.com/watch?v=Ux058jpRB9Y)
  - [Rotate Image - Leetcode 48 - Arrays & Strings (Python)](https://www.youtube.com/watch?v=-jhbxNJijyE)
- **Spiral Matrix**
  - Given an m by n matrix, return all elements in spiral order. You maintain four boundaries (top, bottom, left, right) and peel one layer at a time, moving right, down, left, then u…
  - [Spiral Matrix](https://leetcode.com/problems/spiral-matrix/)
  - [Spiral Matrix (LeetCode 54) | Full Solution](https://www.youtube.com/watch?v=aqVW8IuXUF0)
  - [Spiral Matrix - Leetcode 54 - Arrays & Strings (Python)](https://www.youtube.com/watch?v=fcn8qkRcFVM)
- **Set Matrix Zeroes**
  - Given a matrix, if any cell is zero, set its entire row and column to zero, in place. The trick is to record which rows and columns need zeroing before making any changes, using t…
  - [Set Matrix Zeroes](https://leetcode.com/problems/set-matrix-zeroes/)
  - [Set Matrix Zeroes - LeetCode 73 - Python](https://www.youtube.com/watch?v=IJ24FVsgPFU)
  - [Set Matrix Zeroes (LeetCode 73) | Full solution](https://www.youtube.com/watch?v=dSxt3ZCbIqA)
- **Happy Number**
  - A happy number is one that eventually reaches 1 when you repeatedly replace it with the sum of the squares of its digits. Detect whether a number is happy. This is a cycle detecti…
  - [Happy Number](https://leetcode.com/problems/happy-number/)
  - [Happy Number - LeetCode 202 - Python](https://www.youtube.com/watch?v=8wDuRgQ2dvw)
  - [Happy Number (LeetCode 202) | Full solution](https://www.youtube.com/watch?v=LkD0D0Xy-ro)
- **Pow(x, n)**
  - Implement the power function that raises x to the nth power, including negative exponents, in O(log n). You use fast exponentiation: square the base and halve the exponent at each…
  - [Pow(x, n)](https://leetcode.com/problems/powx-n/)
  - [POW(x,n) | Binary Exponentiation | Leetcode](https://www.youtube.com/watch?v=l0YC3876qxg)
  - [Pow(x, n) Python Solution - LeetCode #50](https://www.youtube.com/watch?v=bP4lhQP7_ao)
- **More Exercises**
  - Below you can find other popular questions covering Math and Geometry. Work through these once you are comfortable with the five above.
  - [Multiply Strings](https://leetcode.com/problems/multiply-strings/)
  - [Detect Squares](https://leetcode.com/problems/detect-squares/)
  - [Plus One](https://leetcode.com/problems/plus-one/)
  - +2 more

## Checklists

### Interview Preparation Tips

- [ ] **Struggle before asking for help**
- [ ] **Ask for hints, not solutions**
- [ ] **Always debrief after solving**
- [ ] **Pattern first, code second**
- [ ] **Revisit problems cold after 3 days**

## Needs a human look

- only 88% of content items matched to graph nodes
