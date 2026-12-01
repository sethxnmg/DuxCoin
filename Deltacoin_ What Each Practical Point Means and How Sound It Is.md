# Deltacoin: What Each Practical Point Means and How Sound It Is

## 1. Give each document a clear identity

**What it means:** Each PDF should have a standard record: for example, a document ID, title, author, version, date, technical category, and links to earlier or related designs. A digital fingerprint (also called a hash) can be calculated from the file. If even a small part of the PDF changes, its fingerprint changes. This helps users check whether the file they received matches the registered version.

**Correctness:** This is technically sound and useful. A fingerprint can show that two files are exactly the same; it does not prove who created the file, whether the author had the right to publish it, or whether the contents are correct. Those need separate checks. A blockchain can store the fingerprint and transaction record, but usually not the full PDF. If the file is stored elsewhere, it still needs reliable hosting and backups. IPFS documentation, for example, explains that content addressing helps identify data, but availability requires someone to keep the data stored or “pinned.” [1] [2]

## 2. Treat the PDF and the token as different things

**What it means:** The PDF contains the technical document. A token is a separate digital record that may point to the PDF and record which account controls the token under the system’s rules. The token can be transferred without the PDF itself being copied onto the blockchain.

**Correctness:** This distinction is sound. A token transfer does not automatically transfer copyright, a patent, a license, or permission to build or sell a design. Those rights depend on the law and on applicable agreements. WIPO explains that buying an NFT generally does not, by itself, transfer copyright; the rights must be stated and transferred separately where required. [3] The proposal should therefore state clearly what the buyer receives—for example, permission to read, modify, manufacture, redistribute, or commercially use the design. A note saying “no legal rights transfer” may help clarify intent, but it cannot replace a clear license or determine every legal outcome.

## 3. Do not rely on an AI score alone to set a price

**What it means:** Software could check required fields, compare a document with standards, find similar documents, and flag missing or unusual information. A score could summarize those checks.

**Correctness:** It is sensible to use software for checks, but a score cannot establish objective market value by itself. A system can measure defined features, such as completeness or similarity to a standard. It cannot reliably prove that a design is safe, useful in practice, legally usable, or in demand unless those things are checked through suitable evidence. A score calculated from other system scores may repeat their errors. Users should be able to see the scoring rules, supporting evidence, and uncertainty, and to challenge mistakes. Prices still depend on actual demand, available alternatives, rights, and buyer willingness to pay. The proposal’s idea of “utility-based pricing” is therefore a design goal, not a proven result.

## 4. Keep unique designs separate from payment units

**What it means:** Each blueprint can be a unique digital asset. Payment can use a separate unit that is interchangeable—for instance, one payment token having the same stated value as another—or ordinary currency. This avoids treating unlike blueprints as if they were equivalent units.

**Correctness:** This is a practical and logically consistent design choice. A pump design and a chip design are different assets, so the documents themselves are not naturally interchangeable. A separate payment token can be fungible, but that does not make the underlying designs equal in quality or value. A payment token also needs clear rules: how it is issued, accepted, priced, and, if relevant, redeemed. The CRS distinguishes fungible tokens from unique tokens and notes that tokenized assets often point to assets stored elsewhere. [1] Calling a token a “currency” or “cryptocurrency” does not by itself establish how it will be treated under law.

## 5. Build a small test before creating a coin economy

**What it means:** Start with one type of technical document and a small group of users. Test whether people can submit and identify documents, check versions, understand the usage terms, find relevant comparisons, and agree on practical prices. Use the results to decide what features are needed.

**Correctness:** This is sound product-development advice. It tests the main unproven assumption: whether engineers or other intended users find the documents useful enough to use, license, or buy. A blockchain does not create demand or prove quality. A normal database may be simpler for an early test. Blockchain may be useful if multiple parties need a shared transaction record and do not want one operator to control it, but it also adds costs and operational choices. CRS identifies adoption, scalability, interoperability, and operational risk as practical challenges for tokenized systems. [1]

## 6. Start with a registry; add blockchain only if it solves a real problem

**What it means:** The first version could be a searchable document catalog with version fingerprints, explicit licenses, and ordinary payments. Add on-chain ownership records or a trade token only if testing shows that shared, transferable records solve a problem users actually have.

**Correctness:** This is a reasonable recommendation, not a technical requirement. A central database is easier to change, moderate, and correct. A blockchain can make records harder to alter unilaterally, but it cannot guarantee that the original entry was true, that a file remains available, or that a contributor owns the rights they claim. CRS notes that recording an asset or transaction on a ledger does not necessarily create or convey legal rights. [1]

## 7. Legal treatment depends on the design and the rights involved

**What it means:** The legal analysis depends on what the token gives its holder, how it is sold, what is promised, who operates the system, and which country’s rules apply.

**Correctness:** This qualification is important. A token label such as “utility,” “coin,” or “not an investment” does not settle its legal status. The SEC source cited below specifically addresses tokenized securities and explains that using a blockchain format does not remove securities-law requirements when the instrument is a security. It should not be read as saying every digital token is a security; classification depends on the particular facts and applicable law. [4] A real launch should obtain legal advice in the relevant jurisdictions, especially if tokens are sold to raise money, imply financial returns, or include rights in others’ work.

## References

[1]: https://www.congress.gov/crs-product/IF12670 "Congressional Research Service: Tokenized Assets"
[2]: https://docs.ipfs.tech/how-to/best-practices-for-nft-data/ "IPFS: Best Practices for Storing NFT Data"
[3]: https://www.wipo.int/en/web/wipo-magazine/articles/non-fungible-tokens-nfts-and-copyright-42365 "WIPO: Non-fungible tokens and copyright"
[4]: https://www.sec.gov/newsroom/speeches-statements/corp-fin-statement-tokenized-securities-012826-statement-tokenized-securities "SEC: Statement on Tokenized Securities"