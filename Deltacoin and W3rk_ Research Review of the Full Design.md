# Deltacoin and W3rk: Research Review of the Full Design

## What the design is proposing

Deltacoin is proposed as a network for registering technical PDFs, recording their provenance and derivatives, assessing their utility, and enabling token transfers or marketplace activity. W3rk is proposed as an algorithmic audit and reward mechanism: it checks documents against standards or benchmarks and may reward documents or contributions that provide value to network participants.

The design combines distinct functions: document storage, file-integrity verification, provenance records, access control, token issuance and transfer, custody, usage licenses, technical appraisal, and market pricing. These functions can be integrated, but one does not automatically provide or prove another.

The research establishes that many individual technical components are feasible. It does not establish that Deltacoin or W3rk has implemented them, that a proposed score measures economic value, or that a token would have stable or positive market value. No complete implementation specification, benchmark results, token schedule, market data, or independent audit was provided for review.

## 1. Seed hash, document tree, and provenance

The first registered PDF can be designated as the root document. The system calculates a cryptographic hash from the exact PDF bytes and stores it in a separate record. In Deltacoin terminology, this root hash can be called the **seed hash**. Here, “seed” means the starting reference for a document tree. It is not a secret key and cannot generate later versions.

A hash lets a verifier compare a file with a registered version. If the recalculated hash matches, the files are identical at the byte level. If it does not match, they differ. Hashing does not establish who created the file, whether the content is true, who owns it, or whether a change was authorized. NIST’s hash standard defines message digests as a mechanism for detecting changes, not as proof of authorship or legal title. [1]

Each revision or derivative should receive its own document ID and hash, and its record should point to its parent ID and hash. The platform can then display a tree or graph of registered versions, declared derivations, and supporting documents. The relationship should be typed where practical: for example, revision, translation, excerpt, correction, derivative, or dependency. A parent link proves that the platform recorded the relationship; it does not prove the actual creative process or that a derivative is legally authorized. W3C’s provenance model similarly distinguishes entities, activities, agents, derivations, and responsibility. [2]

A digital signature can bind a particular cryptographic key to a registration record. A valid signature supports that the record was signed by the holder of that key; identity verification is still needed to connect the key to a person or organization. Trusted timestamps, signing authority, key recovery, and revocation also need separate rules. [3]

For many records, a Merkle tree can compactly commit to a set of registrations. A proof can show that a particular record is included under a published Merkle root. A consistency proof can show that a later tree retains earlier entries. The root itself does not reveal every entry, prove the entries are truthful, or prevent an operator from showing inconsistent versions to different users without independent monitoring. [4]

**Practical meaning:** The seed hash and tree can establish **file integrity and recorded network lineage**. If signed, identity-checked records and independently monitored commitments are added, they can strengthen claims about who submitted what and when. They do not by themselves establish original authorship, legal ownership, truth, quality, or utility.

## 2. File storage and availability

Full PDFs should generally be stored off-chain. The ledger can record the document ID, hash or content identifier, version links, license reference, and transaction history. This avoids putting large documents directly into blockchain data and makes it easier to store or update file delivery infrastructure.

IPFS uses content addressing: the identifier depends on the content, and retrieved blocks can be checked against that address. This supports integrity verification when content is retrieved. It does not promise that the content will remain available. A file needs one or more operators to keep and serve it, such as pinned nodes or a storage provider. The platform needs backups, availability monitoring, retention terms, and a recovery plan. [5]

A public file network is not automatically confidential. If a PDF or identifying metadata is public, anyone may be able to retrieve, copy, or analyze it. Even a public hash can disclose that a known file is registered when an observer can compare its own copy with the hash. Keep confidential files and personal information off public ledgers and public storage unless the security and privacy implications have been assessed.

## 3. Confidential files and access control

A permissioned network could be useful when selected organizations need to share a common audit record. Hyperledger Fabric, for example, supports private data collections: authorized participants hold the private data, while the broader channel ledger can hold a hash for validation and audit. This demonstrates one technical pattern; it does not make the documents safe without proper file storage, encryption, identity management, and operating controls. [6]

For confidential PDFs, a practical pattern is to keep the content in controlled storage, encrypt it, and release access only after an authorization service checks the user and request. Attribute-based access control can consider user, document, action, and context attributes. Zero-trust guidance says not to infer trust merely from network location or device ownership; authenticate and authorize access to the specific resource. [7] [8]

A token balance or “coin” can meter an approved service—such as a permitted document retrieval, review task, or processing job—but should not be the sole permission to see a confidential file. A user may have sufficient credits but lack role, clearance, training, or project authorization. Conversely, an authorized user should not lose necessary access solely because a token price changes. Make the access decision in the identity and policy system; use credits as a separate accounting or incentive rule.

Audit records should record decisions and events, such as account or pseudonymous identifier, document reference, time, action, result, and policy version. Keep secrets, plaintext files, credentials, and sensitive personal data off public ledgers. Access controls and storage rules must also address copies made after a user downloads or decrypts a file; no ledger can make a recipient forget a file already received.

A private organizational system is technically possible, but this does not imply that the FBI or any other agency uses or endorses Deltacoin. Government use would require review of the particular system, information classification, security controls, procurement requirements, and operating model. A private ledger is not equivalent to approval to store classified information.

## 4. What W3rk could measure

W3rk can be designed to check bounded, verifiable properties. Examples include whether required fields are present, whether calculations or code can be reproduced, whether references resolve, whether a specification matches a published standard, and whether a file matches its registered hash. These are measurable tasks when their inputs, methods, and expected outputs are defined.

Broader judgments—such as whether a document is novel, safe in all settings, useful to many people, or economically valuable—are harder to automate objectively. An algorithm can score evidence under a rubric; that does not make the rubric complete or the conclusion universally true. High-impact or safety-critical assessments may need domain experts, tests, and an appeal route.

W3rk’s proposed utility dimensions could include:

- **Usability:** whether intended users can apply the document;
- **Completeness:** whether required information is present;
- **Safety support:** whether safety claims have relevant tests, citations, or standards behind them;
- **Productivity:** whether use demonstrably reduces work, errors, time, or cost;
- **Reusability:** whether another contributor can build on it;
- **Network contribution:** whether verified projects or documents use or depend on it.

The tree can reveal declared links and later work. The number of child documents alone should not be treated as value: users could create low-quality derivatives or artificial links. Downstream use should be validated and weighted by evidence, such as tested reuse, independent adoption, documented licensing, or operational benefit.

## 5. Proof of useful work and token rewards

“Proof of useful work” is a research direction rather than one settled, production-ready protocol for evaluating arbitrary PDFs. Academic proposals generally define specific computational tasks that can be checked under stated assumptions. Verifying that a calculation ran correctly is different from proving that a document’s claims are true, safe, novel, or valuable. [9]

A workable first version would keep W3rk at the application level: run disclosed checks, collect independent evidence, and allocate capped rewards under published rules. It should not make the broad utility score a consensus-critical mining mechanism until the scoring task and threat model have been demonstrated.

Potential failure modes include:

- **Benchmark gaming:** contributors optimize a public score rather than improve the real document.
- **Sybil submissions:** one person creates many accounts to appear to have broad support.
- **Collusion:** reviewers or contributors coordinate to inflate scores or rewards.
- **Duplicate work:** near-identical submissions receive repeated rewards.
- **Metric bias:** measurable tasks receive rewards while useful but less measurable contributions are ignored.
- **Self-reinforcing scores:** already popular documents receive more attention and then appear more valuable simply because the system uses prior scores or network links.

Possible controls include versioned benchmarks, hidden or rotating tests, deduplication, reviewer independence, rate limits, documented conflicts, evidence requirements, delayed reward settlement, appeals, and per-task reward caps. These reduce some attack opportunities but cannot prove that reviewers are independent or that the benchmark captures real-world usefulness.

Reward design should state what is rewarded—document creation, reproducibility, audit labor, verified adoption, or another contribution—and who funds the rewards. Issuance might come from a fixed reward budget, sponsor fees, or both. Publish the cap, allocation formula, schedule, and treatment of disputed outcomes. Token issuance is a distribution rule, not proof that useful work occurred. A reward may incentivize work; it does not guarantee that the work creates demand or economic benefit. [9] [10]

## 6. Utility score, token supply, demand, and price

These are related but distinct:

1. **Utility score:** an assessment produced under W3rk’s criteria.
2. **Token issuance:** the number of tokens created or allocated under system rules.
3. **Demand:** whether people want to acquire or use the document, service, or token.
4. **Market price:** the amount buyers and sellers actually agree on in a market.

A higher utility score could be one input into a network appraisal or reward. It does not mechanically create demand or a higher sale price. More token issuance may dilute scarcity or increase selling pressure, but the result is not mechanically predictable. A limited supply also does not create demand by itself. A claimed “utility-backed” model needs a clear statement of what utility the token grants and evidence that users value that utility.

A listing price is not proof of market value. A completed trade shows one transaction, not a guaranteed future price. If there are few trades, concentrated holdings, or no redemption mechanism, the displayed price may not be realizable. Use a published rubric for technical utility and a separate market mechanism for observed prices and sales.

## 7. Token design and custody

A document-version token should be distinct from a fungible settlement token. ERC-721 supports individually distinguishable tokens; ERC-1155 can support many token types, including fungible and non-fungible forms. These standards define software interfaces, not Deltacoin’s legal rights, benchmark logic, or governance. [11] [12]

The first version can use ordinary payment. A fungible Deltacoin payment token is optional and adds decisions about supply, issuance, transfer rules, redemption, settlement, and user eligibility. Do not call the system Bitcoin-like without specifying whether the token has a decentralized consensus mechanism, fixed issuance policy, independent validation, and a use as a transferable medium or store of value. A network credit used by one organization is closer to a controlled internal accounting unit than to an open monetary network.

Custody concerns control of keys for supported tokens. It is distinct from custody or hosting of PDFs. Coinbase Prime, Fidelity Digital Assets, and BNY describe institutional digital-asset services, but their public services do not imply support for Deltacoin. [13] [14] [15]

Define self-custody versus third-party custody, key-loss recovery, compromised accounts, approvals, and any freeze or recovery powers. A blockchain transfer may be irreversible unless the token was designed with an authorized correction mechanism. Any administrator power should be disclosed, narrowly scoped, logged, and governed by an explicit process.

## 8. Institutional comparisons

BlackRock’s BUIDL and Franklin Templeton’s BENJI demonstrate that tokenization projects can divide roles among asset manager, transfer agent, tokenization platform, custodian, administrator, and blockchain operator. They are tokenized fund-share arrangements, not direct analogues for technical-document tokens.

For BUIDL, Securitize identifies itself as transfer agent and tokenization platform; BlackRock manages the fund, while BNY is custodian of the fund’s assets and administrator. These roles should not be conflated with each investor’s custody of blockchain keys. [16]

Franklin Templeton describes BENJI as a token representing a share in its OnChain U.S. Government Money Fund. Its transfer agent maintains the official share-ownership record through Franklin’s proprietary Benji platform, using public blockchain networks for transaction activity. Franklin’s description does not present BENJI as a Securitize product. [17]

These examples support separating duties. They do not prove that Deltacoin’s token is a security, a fund share, or supported by those providers. They also do not establish that a public-chain token transfer alone always determines legal ownership of the underlying fund share.

## 9. Rights, authorship, and platform terms

Keep these concepts separate:

- **Authorship:** who created the work.
- **Copyright or other IP ownership:** who holds legally recognized rights.
- **Platform upload license:** what the uploader permits the platform to do to store, process, display, or distribute the document.
- **Buyer license:** what the buyer may do with the document.
- **Token control:** which account controls the token under the network rules.

A token transfer does not automatically transfer copyright or patent rights. The document’s license should state permitted actions—viewing, modifying, manufacturing, commercial use, redistribution—plus scope, duration, territory where relevant, transferability, attribution, and restrictions. A platform’s right to host a PDF is separate from the buyer’s right to use it. WIPO’s discussion of NFTs and copyright reinforces that token purchase does not by itself transfer copyright. U.S. law also distinguishes ownership of a copy from copyright ownership and imposes formalities on certain copyright transfers; other jurisdictions may differ. [18] [19]

## 10. Privacy and records

The privacy notice should explain what personal information and document metadata are collected, why, who receives them, how long they are retained, and what access or deletion controls are available. Do not place names, contact details, identity documents, confidential document contents, or credentials on a public ledger.

A public blockchain is difficult to edit or erase. Therefore, store only the minimum necessary non-sensitive commitments on-chain, and keep changeable personal details and documents off-chain. A hash or wallet address may still be identifying in context. Any privacy design should account for linkage, file copies, backups, and access logs. [6] [20]

## 11. Security, governance, and operational controls

A production system needs a threat model for smart contracts, wallets, storage, access gateways, benchmarks, reviewers, and governance. OWASP lists risks such as access-control flaws, oracle manipulation, logic errors, input-validation failures, reentrancy, and denial of service. Smart contracts should receive testing, independent review, monitoring, and controlled upgrade procedures. An audit is a risk-reduction measure, not a guarantee of security. [21]

Publish who controls document acceptance, scoring criteria, identity checks, token minting, software updates, emergency pauses, dispute review, and storage. If a central operator controls these functions, describe the platform as centrally operated or hybrid rather than claiming the entire system is decentralized. A ledger does not decentralize the off-chain evaluator, file host, administrator, or key custodian.

## 12. Practical development sequence

1. **Registry pilot:** one document category, standard metadata, seed hashes, version links, off-chain storage, clear licenses, and ordinary payment.
2. **Provenance pilot:** signed registrations, optional identity checks, typed parent links, independent verification, and a way to mark disputed claims.
3. **W3rk pilot:** bounded benchmark tasks, versioned scoring rules, sample audits, adversarial testing, independent review, and capped non-consensus rewards.
4. **Marketplace and token pilot:** unique document-version tokens only if users need transferable records; disclose exactly what a transfer represents.
5. **Confidential-workflow pilot:** private storage, encryption, identity-based authorization, limited access grants, and protected audit records. Test revocation and downloaded-copy risks.
6. **Optional settlement or custody integration:** only after defining token supply/use/redemption and confirming provider compatibility.

Measure whether users can find, understand, verify, license, and actually use the documents. Evaluate whether scores predict independently observed outcomes and whether reward rules survive attempts to game them. Do not infer adoption, safety, or value from technical feasibility alone.

## Conclusion

The strongest, most defensible Deltacoin claim is that it can create a **verifiable record of submitted files, their registered relationships, selected audit results, and network transfers**. W3rk could add a **benchmark-based assessment and reward layer** if its task definitions, evidence, limits, and anti-gaming controls are clear. A seed hash and document tree do not prove legal authorship, confidentiality, technical truth, or market value. A utility score can inform rewards or appraisals, but real demand and price must be demonstrated separately.

## References

[1]: https://csrc.nist.gov/pubs/fips/180/4/upd1/final "NIST FIPS 180-4 Secure Hash Standard"
[2]: https://www.w3.org/TR/prov-dm/ "W3C PROV-DM Data Model"
[3]: https://csrc.nist.gov/pubs/fips/186/5/final "NIST FIPS 186-5 Digital Signature Standard"
[4]: https://www.rfc-editor.org/rfc/rfc9162.html "IETF RFC 9162 Certificate Transparency Version 2.0"
[5]: https://docs.ipfs.tech/concepts/lifecycle/ "IPFS Data Lifecycle"
[6]: https://hyperledger-fabric.readthedocs.io/en/latest/private-data/private-data.html "Hyperledger Fabric Private Data"
[7]: https://csrc.nist.gov/pubs/sp/800/162/upd2/final "NIST SP 800-162 Attribute-Based Access Control"
[8]: https://csrc.nist.gov/pubs/sp/800/207/final "NIST SP 800-207 Zero Trust Architecture"
[9]: https://eprint.iacr.org/2017/203.pdf "Proofs of Useful Work"
[10]: https://bitcoin.org/bitcoin.pdf "Bitcoin: A Peer-to-Peer Electronic Cash System"
[11]: https://eips.ethereum.org/EIPS/eip-721 "ERC-721 Non-Fungible Token Standard"
[12]: https://eips.ethereum.org/EIPS/eip-1155 "ERC-1155 Multi Token Standard"
[13]: https://www.coinbase.com/prime/custody "Coinbase Prime Custody"
[14]: https://www.fidelitydigitalassets.com/trading-custody "Fidelity Digital Assets Custody and Trading"
[15]: https://www.bny.com/corporate/global/en/solutions/platforms/digital-assets.html "BNY Digital Assets Solutions"
[16]: https://investors.securitize.io/news/news-details/2024/BlackRock-Launches-Its-First-Tokenized-Fund-BUIDL-on-the-Ethereum-Network-03-20-2024/default.aspx "Securitize: BlackRock BUIDL Roles and Structure"
[17]: https://digitalassets.franklintempleton.com/benji/ "Franklin Templeton BENJI Platform"
[18]: https://www.wipo.int/en/web/wipo-magazine/articles/non-fungible-tokens-nfts-and-copyright-42365 "WIPO NFTs and Copyright"
[19]: https://www.copyright.gov/title17/92chap2.html "U.S. Copyright Act: Copyright Ownership and Transfer"
[20]: https://www.cnil.fr/en/blockchain-and-gdpr-solutions-responsible-use-blockchain-context-personal-data "CNIL Blockchain and GDPR Guidance"
[21]: https://owasp.org/projects/smart-contract-top-10 "OWASP Smart Contract Top 10"