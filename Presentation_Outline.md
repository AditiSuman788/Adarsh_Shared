# Presentation Outline – Sloop Internship (20 min, 19 slides)

> The text under each slide is the full text content for that slide.
> Items in `[brackets]` are placeholders to fill in.

---

## Slide 1 – Title Slide

**Images:** MNIT logo (top-left), Sloop / Swyclr logo (top-right)

**Design and Prototyping of a Hybrid Recommendation Model for the Swipe-to-Discover Feed of Sloop**

Summer Internship at Swyclr Ventures Pvt. Ltd., Jaipur

Presented By:
- Aditi [Surname]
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
- Learning Phase
- Implementation – Content-based and Collaborative Filtering
- Testing and Results
- Challenges and Solutions
- Learnings From Internship
- Conclusion and Future Scope

---

## Slide 3 – Company Overview

**Images:** Sloop logo + Swyclr Ventures letterhead (from Gaurav's report)

**Swyclr Ventures Pvt. Ltd.**
- Technology startup based in Jaipur, Rajasthan
- Address: 180 Shree Ram Vihar, Mahal Yojna, Jagatpura, Jaipur – 302033
- Director: Mr. Priyansh Joshi
- Flagship product: **Sloop** – a community app to swap and trade second-hand items
- Vision: one trusted platform for second-hand trading

---

## Slide 4 – About Sloop – Features

**Image:** Sloop "Swipe to discover" app screen (from Gaurav's presentation)

**Problem:** Second-hand trading is informal, unverified and hard to discover

**Key Features (relevant to the project)**
- **Swipe to Discover** – Card-based swipe feed
  - Swipe right = interested, swipe left = not interested
- **Add Product** – listing with photos, category, condition and estimated worth
- **Show Interest** – right swipe sends a purchase request to the seller
- **Chat with Seller** – buyer and seller confirm price and details
- **Purchase** – buyer buys the item from the seller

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
- No personalisation → users see irrelevant items → fewer purchases

**Objective**
- Build a prototype recommendation model that decides the next product after every swipe

**Scope**
- Product data and swipe history of Sloop users

**Deliverables**
- Working prototype of the recommendation model
- Test report and future-scope recommendations

---

## Slide 8 – Ramp-up Phase (Week 1)

**Image:** Product card cropped from the Sloop app screen, with callouts – Estimated worth, Product photo, Location / distance, Title and price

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
| Swipe-based apps | Swipe-based ranking | Swipes are free feedback signals |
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

## Slide 11 – Learning Phase – TF-IDF

- Converts product text into a numeric vector
- **TF** (Term Frequency) – how often a word appears in a product
- **IDF** (Inverse Document Frequency) – how rare the word is across all products
- Rare, meaningful words get higher weight; common words get lower weight

**TF-IDF = TF × log(N / DF)** (N = total products, DF = products containing the word)

**Diagram:** Product text "Nike running shoes, used" → tokens (nike | running | shoes | used) → TF-IDF table

| Word | TF | IDF | TF-IDF |
|---|---|---|---|
| nike | 0.25 | 2.3 | 0.58 |
| running | 0.25 | 1.6 | 0.40 |
| shoes | 0.25 | 1.2 | 0.30 |
| used | 0.25 | 0.4 | 0.10 |

---

## Slide 12 – Learning Phase – Cosine Similarity

**Diagram:** 2D graph (x-axis = Feature 1 "shoes", y-axis = Feature 2 "running") with vectors A (4, 1.5) and B (2, 3) from the origin and the angle θ marked between them

**cos θ = (A · B) / (|A| × |B|)**

**Worked example**
- A · B = 4 × 2 + 1.5 × 3 = 12.5
- |A| = 4.27, |B| = 3.61
- cos θ = 12.5 / (4.27 × 3.61) = **0.81** → θ ≈ 36° → products A and B are quite similar

**Diagram:** three small cases – θ = 0° (cos = 1, same direction) | θ = 45° (cos = 0.71, partly similar) | θ = 90° (cos = 0, not similar)

---

## Slide 13 – Content-based Filtering on Sloop Products

**Product Profile**
- Text features: title + category + sub-category + brand + condition + description + tags / keywords + colour / size + location + bill available (yes / no)
- Numeric features: price / estimated worth (price band) + age of product + seller rating + listing date

**Method**
- Text features converted to TF-IDF vectors
- Numeric features normalised and scored separately
- Cosine similarity matrix between all products
- Right swipe on product X → top 10 products similar to X
- Handles new listings from day one

**Diagram:** Product similarity matrix (sample) – P1 Nike running shoes, P2 Study table, P3 Adidas sports shoes, P4 Office chair, P5 Puma sneakers; row P1 highlighted
- Right swipe on P1 → **P3 (0.82)** shown next, then **P5 (0.64)**

---

## Slide 14 – Collaborative Filtering on Sloop Users

**User Profile**
- Behaviour signals: purchase history + purchase requests sent + chats with sellers + search history + time spent on card + swipes (right = like, left = dislike)
- Profile attributes: location + age group + preferred categories + budget range

**Weighted Interaction Score**
- Purchase = 5 | Purchase request = 4 | Chat = 3 | Right swipe = 2 | Long view = 1 | Left swipe = −1

**Method**
- Cosine similarity between users → top 5 similar users
- Products liked by similar users, not yet seen by the user, are recommended
- Brings variety beyond similar-looking items

**Diagram:** User–product interaction matrix (sample)

| | P1 | P2 | P3 | P4 | P5 |
|---|---|---|---|---|---|
| U1 (target) | 2 | – | 5 | ? | ? |
| U2 | – | 4 | – | 2 | – |
| U3 | 2 | – | 5 | 5 | – |
| U4 | – | −1 | – | 3 | 4 |

- U1 is most similar to **U3** (cos = 0.73) → U3 bought **P4** → P4 recommended to U1

---

## Slide 15 – Hybrid Model – Choosing the Next Card

**Final Score = w₁ × Content Score + w₂ × Collaborative Score**

- New user (no swipes) → popularity-based fallback
- Few swipes → higher weight on content-based
- More swipes → higher weight on collaborative
- Filters: remove own products and already-seen products
- Highest-scoring product → next card in the swipe deck

**Diagram:** Content-based score + Collaborative score → Weighted sum (w₁, w₂) → Filters (remove own and seen) → Rank → Next card

**Diagram:** Weight shift bars – New user: popularity only | Few swipes (< 5): w₁ = 0.7, w₂ = 0.3 | More swipes (≥ 5): w₁ = 0.3, w₂ = 0.7

---

## Slide 16 – Testing and Results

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

**Diagram:** Bar chart – Precision@10 by model (sample): Random feed 0.35 | Popularity 0.48 | Content-based 0.61 | Collaborative 0.58 | **Hybrid 0.70**

---

## Slide 17 – Challenges and Solutions

| Challenge | Solution |
|---|---|
| Cold start – new users | Popularity-based fallback |
| Cold start – new products | Content-based similarity |
| Sparse swipe data | Higher weight on content-based |
| Repeated / already-seen items | Seen-item filter |
| Popularity bias | Mix of content and collaborative scores |

**Diagram:** Cold-start decision flow – Next card requested → New user? (Yes → Popularity-based) → No → Fewer than 5 swipes? (Yes → Content-heavy, w₁ = 0.7) → No → Collaborative-heavy (w₂ = 0.7)

---

## Slide 18 – Learnings From the Internship

**Technical**
- Applied **TF-IDF** and **cosine similarity** on real product data
- Built **content-based** and **collaborative filtering** end to end

**Professional**
- Compared models against business constraints
- Worked with a mentor in a startup team

**Personal**
- Learned a new domain quickly through self-study
- Presented work and took feedback

**Diagram:** Skill growth bars (self-assessed, out of 5) – Recommender systems 1 → 4 | Python / pandas 2 → 4 | Data analysis 2 → 4

---

## Slide 19 – Conclusion and Future Scope

**Conclusion**
- Built a working prototype of a hybrid recommendation model for Sloop's swipe feed
- Each swipe now decides the next relevant product

**Future Scope**
- Matrix factorisation once data grows
- Use product images for similarity
- A/B testing in the live app

**Diagram:** Roadmap arrows – Now: Hybrid prototype → Next: Matrix factorisation → Then: Product images for similarity → Later: A/B testing in the live app

**Thank You**

---

## To-Do – Speaker Notes

- [x] **Slide 10 (Models Evaluated):** add the mentor discussion and decision to the speaker notes (not on the slide)
  - Sloop's constraints: early-stage startup → small dataset; new users and new listings every day (cold start); model must be simple and explainable
  - Selected: hybrid of content-based + collaborative filtering – covers each other's weaknesses
  - Popularity-based: not selected as main model (not personalised) – kept only as fallback for brand-new users
  - Matrix factorisation: not selected (needs large data, hard to explain) – kept for future scope
