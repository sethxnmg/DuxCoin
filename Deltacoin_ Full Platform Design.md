# Deltacoin: Full Platform Design

## 1. What the platform is

Deltacoin is a digital-document network for registering technical PDFs, recording their versions and transfers, and allowing users to create linked derivative documents. The network may also provide search, review, appraisal, and a marketplace.

The design separates six functions:

1. storing PDF files;
2. recording document identity and version history;
3. issuing and transferring document tokens;
4. safeguarding users’ token keys;
5. granting permission to use document contents; and
6. estimating document quality or market prices.

These functions must not be described as if one automatically proves or provides the others. A file fingerprint is not authorship. A token transfer is not automatically a copyright transfer. An AI score is not a sale price. Custody of a token is not storage of its PDF.

## 2. Recommended initial model

Start Deltacoin as a document registry and marketplace, not as a new currency backed by claimed technical utility.

Each registered document version is a distinct digital item. Use ordinary payment for initial marketplace transactions. Do not claim that a PDF or an AI score guarantees a token’s price or that a token is redeemable for a fixed amount.

If on-chain records are needed, use a unique token for each registered document version. A standard such as ERC-721 provides a common interface for unique tokens and transfers. ERC-1155 can represent multiple token types, including fungible and non-fungible types, but it should only be used when Deltacoin actually needs those forms. A token standard handles token records and transfers; it does not determine copyright or other legal rights. [1] [2]

A separate fungible payment token is a later, optional component. It should not be treated as interchangeable with unique document tokens. Issuing a payment token would require its own supply, redemption, transfer, and compliance design. Until that work is done, ordinary payments are clearer.

## 3. Document registration

For each upload, the platform creates a record with:

- a unique document ID;
- title, category, file type, and version;
- submitter account and submission time;
- a statement of whether the author identity is merely claimed or verified;
- the document’s usage license or a link to it;
- a cryptographic hash of the exact PDF;
- links to parent, revised, or related documents; and
- review status and any appraisal record.

The platform should distinguish **submitted**, **identity-verified**, **author-verified**, and **rights-checked**. These labels describe what checks were completed. They must not be used interchangeably.

The submitter signs a platform statement that the information they provide is accurate to the best of their knowledge and that they have authority to submit the file. This is a claim and provides an accountability trail; it is not independent proof of ownership.

## 4. File fingerprint and version history

The platform calculates a cryptographic hash from the exact PDF bytes. It stores the hash separately, in the document record or on the ledger. It must not append the hash to the same PDF being fingerprinted, because changing the PDF changes its hash.

The first registered version is the root document. Its hash is the tree’s root fingerprint, called the **seed hash** in the Deltacoin design. “Seed” here means the starting reference for the document tree; it is not a secret seed phrase, encryption key, or a number from which later files can be recreated. The root record also stores the document ID, submission time, submitter account, and any identity or authorship checks performed.

Every revision or derivative receives its own document ID and hash. Its registration record points to the parent document ID and hash and records the submitting account, time, and applicable license reference. A document may also list supporting documents or other dependencies. These parent and support links form a document tree or graph. A branch can be checked by following its recorded links and recalculating each file’s hash. An optional Merkle root may summarize a set of tree records, but the ordinary root-file hash alone does not contain or generate the tree.

A matching hash shows that a file is identical to the version recorded at that node. A mismatch shows that the files differ. Neither result says whether a change was authorized, accidental, or malicious. Signed registration records can show that a particular key signed a particular file record; identity checks can help link a key to an account or person. These checks can support authenticity and provenance claims within Deltacoin. They do not, by themselves, prove that the first submitter created the work or legally owns it. The platform should describe this as **verified network origin and file lineage**, not conclusive proof of authorship. [3] [4]

## 5. File storage and access

Store full PDFs off-chain in platform-managed storage or in a decentralized storage network such as IPFS. The ledger stores the document ID, hash, version links, and token events—not the full PDF.

If using IPFS, the platform must arrange persistent storage, such as pinning files on reliable nodes or using a storage provider. An IPFS content identifier helps identify content, but it does not guarantee that the content will remain available. Provide backups and an availability plan. [3]

The platform must label documents as public, restricted, or private. Do not publish confidential or personal information to a public chain or public file network. Public hashes can also reveal that a known file has been registered if someone already has that file and can compare its hash. The platform should explain this limitation.

## 6. Token model and transfers

A document token represents a record in Deltacoin’s registry and control of that token under the network rules. Each unique document version has its own token or registry entry. A derivative gets its own record and points to its parent.

A token transfer changes the recorded token holder or controller. It does not copy, move, or delete the PDF. It does not automatically grant copyright, patent rights, manufacturing permission, or other rights in the document. The user interface should say “token holder” or “recorded controller” unless the system has separately established a legal ownership relationship.

The marketplace should show the token ID, document hash, file link, version history, usage license, transfer history, W3rk utility score, technical-review status, and version-specific price check before a buyer confirms a trade. Clearly distinguish the estimate from the seller’s asking price and completed-sale records. If a trade includes a license, the license must state the permitted use, scope, duration, transferability, and any payment or attribution terms. The transaction record should identify the specific license version accepted by buyer and seller.

A token transfer can be described as transferring network-recorded custody or control. Do not describe it as transferring legal title or ownership of the document unless the applicable legal instrument actually does so.

## 7. Wallets and custody providers

Users may hold keys themselves or choose a third-party custodian if one supports Deltacoin’s token and network. A custodian can protect or control keys for supported digital assets. It does not automatically host PDFs, authenticate authors, assess technical usefulness, grant licenses, or determine legal ownership.

Coinbase Prime, Fidelity Digital Assets, and BNY describe institutional custody or digital-asset services. Their existence is evidence that custody is a distinct industry function; it is not evidence that they support Deltacoin. Any provider integration requires confirmation of supported network, token type, account eligibility, and service terms. [5] [6] [7]

The platform must state clearly whether it offers self-custody, custodial accounts, or both. It should document key recovery, lost-key handling, compromised accounts, user approvals, and any limits on freezing or recovering tokens. If a custodian can freeze, recover, or transfer assets, explain who can authorize those actions and under what conditions.

## 8. Sub-coins and derivative documents

A sub-coin is a distinct token or registry item linked to a revised or derivative PDF. Its record includes its parent document ID and hash, its own file hash and version, submitter, timestamp, and license information. The original root entry remains unchanged. Each branch adds a new record so the network can display the file lineage and the supporting documents or dependencies declared for that branch.

The tree shows the relationships recorded in Deltacoin. It can verify that a branch file matches its recorded hash and that the registered branch points back to a particular root. It does not prove that the derivative is original, technically sound, legally authorized, or more valuable. If the source license restricts modification or commercial use, minting a sub-coin does not override that restriction.

The platform should support reporting and review of duplicate, misleading, or allegedly unauthorized documents. Review outcomes should be recorded without silently rewriting the original history. Where necessary, mark records as disputed, restricted, or removed from discovery while preserving a clear audit trail of the platform action.

## 9. W3rk review, utility, and PDF price check

Keep technical review, utility assessment, and market price information separate. Each answers a different question: does the file meet specified checks; how does it help participants under W3rk's rubric; and what market evidence is available for comparable documents?

Within Deltacoin, **utility** is assessed using evidence about how a document helps participants. The published rubric may consider whether it is usable, whether its safety claims are supported by suitable tests or standards, whether it improves productivity, whether it can be reused or built upon, and whether other registered documents rely on or support it. A document tree can show declared dependencies and later work that builds on a document. The number of descendants or links alone is not proof of usefulness: links should be validated and weighted by evidence of actual use or contribution.

**Technical review** may check whether required fields are present, whether calculations follow a published method, whether references are supplied, and whether a document matches stated standards. Automated systems may flag possible problems. Human reviewers or qualified testing may be needed for safety-critical claims. Each review should state what was checked, the evidence and benchmark version, the date, uncertainty, and whether a human reviewed it.

### PDF price-check anchor

For each registered PDF version, the marketplace should provide a **price check**: a reference estimate or range to help users compare that document with related documents and recorded transactions. This is similar in purpose to a trading-card marketplace's card price check, but technical PDFs are not standardized collectibles. Their versions, usage rights, technical quality, and buyer needs can differ substantially.

The price check may consider comparable registered documents, their versions and licenses, completed Deltacoin sales, current listings, available supply and demand, and verified evidence of use. W3rk's utility score and technical-review results may be inputs, but must remain distinct from sales data. The disclosed method should explain how comparisons are selected, how recency and similarity are considered, and how sparse or conflicting data affect the result. Self-reported use, downloads, or derivative links alone should not be enough to raise an estimate.

Each price check belongs to a **specific document version and hash**. A revision or sub-coin receives its own check because its content, rights, and utility may differ. Its parent history supplies context, but the parent's estimate is not automatically inherited. If there are too few comparable completed sales, the platform should say “insufficient transaction data” or show a low-confidence range rather than imply false precision.

Display these figures separately:

- **W3rk utility score:** assessment under published utility criteria;
- **technical-review status:** what checks were performed and their outcomes;
- **price-check estimate or range:** Deltacoin's comparison based on disclosed inputs;
- **asking price:** what the seller currently requests; and
- **completed sale price:** what a buyer actually paid in a recorded transaction.

For each check, retain the version ID and hash, estimate or range, currency or unit, time calculated, method version, comparable records or data sources, confidence and limitations, and any human review or correction. Keep a history of revised estimates instead of silently replacing earlier checks.

The price check is a **market reference anchor**, not a guaranteed sale price, minimum value, redemption promise, or appraisal of legal rights. A higher utility score may inform a higher estimate only when the published method justifies that link and evidence supports it. A score or estimate does not create demand. Market price still depends on buyers' and sellers' choices, the rights offered, alternatives, supply, liquidity, and actual transactions. Established valuation guidance distinguishes valuation methods and their assumptions; it does not validate a Deltacoin-specific PDF pricing formula. [12] [13]

An AI or algorithmic score or price check is not automatically objective market value, technical certification, safety approval, legal clearance, or a guaranteed price. Provide a correction or appeal process. Do not automatically mint more tokens or promise a redemption amount based on a score or estimate.

## 10. Marketplace and settlement

The first version should use ordinary payment methods through a qualified payment service provider. The platform should show transaction price, applicable fees, license terms, refunds or cancellation rules, and transfer status.

A smart-contract escrow may be considered later if users need delivery-versus-payment settlement. It should only release payment and token when the defined conditions are met. Escrow code cannot verify whether a blueprint works, whether its author owns it, or whether the license is enforceable unless the system has an external process for those checks.

Do not build cross-chain bridges into the first release. Different networks may not share a single ownership record. If cross-chain transfer is added, define which record is authoritative and how duplicate or wrapped tokens are prevented.

## 11. Governance and administrative controls

Publish who controls each function: document acceptance, identity checks, appraisal rules, token minting, software upgrades, emergency pauses, dispute review, and changes to terms.

For an initial platform, it is acceptable to state that the operator controls moderation, storage, and scoring. Do not call those functions decentralized unless the actual control is distributed. A blockchain can make certain ledger records difficult to alter, but it does not decentralize file hosting, identity checks, appraisal, or governance by itself. [8]

If smart contracts are used, apply role-based permissions, independent security review, tested upgrade and pause controls, monitoring, incident procedures, and a public change log. OWASP identifies access-control flaws, price-oracle manipulation, logic errors, input validation failures, and reentrancy among major smart-contract risks. [9]

## 12. Privacy and platform terms

The platform’s privacy notice should state what personal data it collects, why it is needed, who can access it, what it shares with service providers, how long it retains it, and how a user can request access or deletion where available. The upload license should separately state what permission the user grants Deltacoin to host, display, process, and distribute a document.

The document license to a buyer is a third, separate matter. A platform’s right to host a PDF does not mean the buyer receives rights to use the PDF, and the buyer’s token transfer does not automatically convey copyright. WIPO explains that NFT purchase does not generally transfer copyright by itself. [4]

Avoid putting names, email addresses, identity documents, or private PDF contents on a public ledger. Use account controls and, where appropriate, verified identity records off-chain. Do not promise that personal data can be fully erased from an immutable public ledger after it has been written there.

## 13. Institutional comparison

BlackRock’s BUIDL demonstrates that tokenized financial products can divide roles among an asset manager, tokenization platform and transfer agent, custodian, administrator, and blockchain. Securitize describes itself as BUIDL’s transfer agent and tokenization platform; BNY custodies the fund’s underlying assets and serves as administrator. BUIDL tokens represent interests in a fund under its offering terms. [10]

Franklin Templeton describes BENJI as a token representing a share in its OnChain U.S. Government Money Fund, with the official share record maintained through Franklin’s proprietary Benji platform. Franklin’s description does not present BENJI as a Securitize product. [11]

These examples support separating duties. They do not show that Deltacoin documents are fund shares, that these firms will custody Deltacoin, or that the token designs are legally equivalent.

## 14. Phased implementation

**Phase 1 — Registry test:** One technical-document category, account submissions, hashes, version links, off-chain file hosting, explicit licenses, search, ordinary payment, and a basic version-specific price-check display. Where there is not enough comparable transaction data, display “insufficient transaction data” rather than inventing a number. Test with a small group of intended users.

**Phase 2 — Provenance and review:** Add verified author options, digital signatures, derivative links, moderation, transparent technical checks, review history, and dispute handling.

**Phase 3 — On-chain document tokens:** If users need portable, independently verifiable transfer records, add a standard unique token per document version. Test wallets, recovery, marketplace behavior, and contract security before production.

**Phase 4 — Optional settlement token or custody integrations:** Only add a fungible token or institutional custodian if users have a clear need and the system has defined supply, redemption, settlement, custody, and applicable regulatory requirements. Do not imply stable value, investment return, or legal status from the token name.

## 15. Conditions for release

Before production, the platform should have:

- a published document schema and versioning method;
- a tested hash and file-retrieval process;
- redundant storage and backups;
- clear labels for claimed versus verified identity and rights;
- explicit upload, buyer-use, privacy, and marketplace terms;
- disclosed W3rk criteria and price-check methodology, data sources, confidence limits, estimate history, and correction/appeal process;
- documented token, wallet, key-recovery, and transfer rules;
- smart-contract tests and independent security review, if contracts are used;
- named operational owners for moderation, incidents, and governance; and
- a jurisdiction-specific review of the actual token sale, transfer, license, and operating model before a public launch.

Legal review is not required for software to run. It is a risk-control step for the people operating the service when their specific activities may carry legal duties. No platform design can guarantee compliance everywhere without knowing where and how it will operate.

## References

[1]: https://eips.ethereum.org/EIPS/eip-721 "ERC-721 Non-Fungible Token Standard"
[2]: https://eips.ethereum.org/EIPS/eip-1155 "ERC-1155 Multi Token Standard"
[3]: https://docs.ipfs.tech/how-to/best-practices-for-nft-data/ "IPFS Best Practices for NFT Data"
[4]: https://www.wipo.int/en/web/wipo-magazine/articles/non-fungible-tokens-nfts-and-copyright-42365 "WIPO Non-fungible Tokens and Copyright"
[5]: https://www.coinbase.com/prime/custody "Coinbase Prime Custody"
[6]: https://www.fidelitydigitalassets.com/trading-custody "Fidelity Digital Assets Custody and Trading"
[7]: https://www.bny.com/corporate/global/en/solutions/platforms/digital-assets.html "BNY Digital Assets Solutions"
[8]: https://www.congress.gov/crs-product/IF12670 "Congressional Research Service Tokenized Assets"
[9]: https://owasp.org/projects/smart-contract-top-10 "OWASP Smart Contract Top 10"
[10]: https://securitize.io/learn/press/blackrock-launches-first-tokenized-fund-buidl-on-the-ethereum-network "Securitize Announcement on BlackRock BUIDL"
[11]: https://digitalassets.franklintempleton.com/benji/ "Franklin Templeton BENJI Platform"
[12]: https://www.wipo.int/en/web/business/ip-valuation "WIPO: Valuing Intellectual Property Assets"
[13]: https://ivsc.org/standards/ "International Valuation Standards Council: International Valuation Standards"
