# Presentation Outline – Sloop Internship (20 min, 20 slides)

> The text under each slide is the full text content for that slide.
> Items in `[brackets]` are placeholders to fill in.

---

## Slide 1 – Title Slide

**Design and Prototyping of a Hybrid Recommendation Model for the Swipe-to-Discover Feed of Sloop**

Summer Internship at Swyclr Ventures Pvt. Ltd., Jaipur

Presented By:
- Adarsh Kumar Malviya
- [Roll No.]
- [Group]

Mentor:
- Mr. Priyansh Joshi
- Director, Swyclr Ventures Pvt. Ltd.

Department of [Department]
Malaviya National Institute of Technology Jaipur, Rajasthan

---

## Slide 2 – Contents

- Company Overview
- About Sloop – Features
- Sloop Architecture
- Internship Timeline
- Problem Statement and Objectives
- Ramp-up Phase
- Exploratory Study
- Mentor Discussion and Decision
- Learning Phase
- Implementation – Content-based and Collaborative Filtering
- Testing and Results
- Challenges and Solutions
- Learnings From Internship
- Conclusion and Future Scope

---

## Slide 3 – Company Overview

**Swyclr Ventures Pvt. Ltd.**
- Technology startup based in Jaipur, Rajasthan
- Address: 180 Shree Ram Vihar, Mahal Yojna, Jagatpura, Jaipur – 302033
- Director: Mr. Priyansh Joshi
- Flagship product: **Sloop** – a community app to swap and trade second-hand items
- Vision: one trusted platform for second-hand trading

---

## Slide 4 – About Sloop – Features

**Problem:** Second-hand trading is informal, unverified and hard to discover

**Key Features (relevant to the project)**
- **Swipe to Discover** – Tinder-style product feed
  - Swipe right = interested, swipe left = not interested
- **Add Product** – listing with photos, category, condition and estimated worth
- **Interest and Match** – right swipe notifies the owner and creates a match
- **Chat** – matched users arrange the swap

---

## Slide 5 – Sloop Architecture

**Flow:** User Swipe → Stored as Like / Skip → Recommendation Model (Content-based + Collaborative) → Next Card

- App sends each swipe event to the backend
- Backend stores the swipe as like / skip and requests the next product
- Recommendation module ranks unseen products for the user
- Top-ranked product is returned as the next card
- All ranking logic runs on the server, not on the phone

---

## Slide 6 – Internship Timeline

| Phase | Week | Activity |
|---|---|---|
| Ramp-up | Week 1 | Onboarding, understanding Sloop |
| Exploratory Study | Week 2–3 | Survey of recommendation models |
| Mentor Discussion | End of Week 3 | Final approach selected |
| Learning | Week 4–5 | TF-IDF, cosine similarity, practice prototype |
| Implementation | Week 6–7 | Content-based + collaborative model for Sloop |
| Testing | Week 8 | Scenario testing and refinement |
| Demo and Documentation | Week 9 | Demo to mentor, handover |

Duration: [19 May 2026 – 21 July 2026]

---

## Slide 7 – Problem Statement and Objectives

**Problem Statement**
- Swipe feed showed products in random / newest-first order
- No personalisation → users see irrelevant items → fewer matches

**Objective**
- Build a prototype recommendation model that decides the next product after every swipe

**Scope**
- Product data and swipe history of Sloop users

**Deliverables**
- Working prototype of the recommendation model
- Test report and future-scope recommendations

---

## Slide 8 – Ramp-up Phase (Week 1)

- Company onboarding and introduction to the Sloop team
- Used the Sloop app as a normal user
- Studied the swipe feed and product listing flow
- Understood available data: product details and swipe actions
- Identified the gap: feed is not personalised

---

## Slide 9 – Exploratory Study – Platforms Studied

| Platform | Approach Used | Lesson for Sloop |
|---|---|---|
| Netflix | Matrix factorisation | Needs millions of ratings |
| Amazon | Item-to-item collaborative filtering | Simple and explainable |
| Tinder | Swipe-based ranking | Swipes are free feedback signals |
| OLX / Quikr | Category and "similar ads" | Content similarity suits second-hand items |

---

## Slide 10 – Exploratory Study – Models Evaluated

| Model | How it Works | Strength | Weakness for Sloop |
|---|---|---|---|
| Popularity-based | Show most liked items to all | Simple, works for new users | Not personalised |
| Content-based Filtering | Recommend items similar to liked items | Works with little data, handles new listings | Low variety |
| Collaborative Filtering | Recommend what similar users liked | Learns from community | Cold start for new users |
| Matrix Factorisation | Learns hidden taste factors | High accuracy at scale | Needs large data, hard to explain |

**Score (out of 5 per criterion):** Popularity – 19 | Content-based – 22 | Collaborative – 21 | Matrix Factorisation – 15

---

## Slide 11 – Mentor Discussion and Decision

**Sloop's Constraints**
- Early-stage startup → small dataset
- New users and new listings every day (cold start)
- Model must be simple and explainable

**Decision**
- **Hybrid Model = Content-based + Collaborative Filtering**
- Popularity-based as fallback for brand-new users
- Matrix factorisation kept for future scope

---

## Slide 12 – Learning Phase – Core Techniques

**TF-IDF (Term Frequency – Inverse Document Frequency)**
- Converts text into numeric vectors
- Rare, meaningful words get higher weight

**Cosine Similarity**
- Measures angle between two vectors
- 1 = very similar, 0 = not similar

**Content-based Filtering** – item-to-item similarity
**Collaborative Filtering** – user-to-user similarity

---

## Slide 13 – Practice Prototype – Travel Recommendation System

**Content-based Filtering**
- City profile = description + best time to visit + mode of transport
- TF-IDF + cosine similarity between cities
- Output: top 10 similar cities

**Collaborative Filtering**
- User profile = travel style, trip type, transport, travel partner, places visited
- Cosine similarity between users → top 5 similar users
- Output: cities recommended from similar users

[Sample output table / screenshot]

---

## Slide 14 – Content-based Filtering on Sloop Products

- Product profile = title + category + condition + description
- Products converted to TF-IDF vectors
- Cosine similarity matrix between all products
- Right swipe on product X → top 10 products similar to X
- Handles new listings from day one

---

## Slide 15 – Collaborative Filtering on Sloop Users

- User–product interaction from swipe history
  - Right swipe = like, left swipe = dislike
- Cosine similarity between users → top 5 similar users
- Products liked by similar users, not yet seen by the user, are recommended
- Brings variety beyond similar-looking items

---

## Slide 16 – Hybrid Model – Choosing the Next Card

**Final Score = w₁ × Content Score + w₂ × Collaborative Score**

- New user (no swipes) → popularity-based fallback
- Few swipes → higher weight on content-based
- More swipes → higher weight on collaborative
- Filters: remove own products and already-seen products
- Highest-scoring product → next card in the swipe deck

---

## Slide 17 – Testing and Results

| Test Scenario | Expected Behaviour | Result |
|---|---|---|
| New user | Popular products shown | [Pass] |
| User with swipe history | Personalised products shown | [Pass] |
| New product listing | Content-based similarity used | [Pass] |
| Repeated product | Not shown again | [Pass] |

- Test data: 50 test users, 1,200 products
- Precision@10: **0.70** (hybrid model) vs **0.35** (random feed)
- Repeat filter: 0 repeated products
- Weights and filters refined after testing

---

## Slide 18 – Challenges and Solutions

| Challenge | Solution |
|---|---|
| Cold start – new users | Popularity-based fallback |
| Cold start – new products | Content-based similarity |
| Sparse swipe data | Higher weight on content-based |
| Repeated / already-seen items | Seen-item filter |
| Popularity bias | Mix of content and collaborative scores |

---

## Slide 19 – Learnings From the Internship

**Technical**
- Applied **TF-IDF** and **cosine similarity** on real product data
- Built **content-based** and **collaborative filtering** end to end

**Professional**
- Compared models against business constraints
- Worked with a mentor in a startup team

**Personal**
- Learned a new domain quickly through self-study
- Presented work and took feedback

---

## Slide 20 – Conclusion and Future Scope

**Conclusion**
- Built a working prototype of a hybrid recommendation model for Sloop's swipe feed
- Each swipe now decides the next relevant product

**Future Scope**
- Matrix factorisation once data grows
- Use product images for similarity
- A/B testing in the live app

**Thank You**
