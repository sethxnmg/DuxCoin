# Deltacoin Platform Design: Research-Based Draft

## 1. Purpose

Deltacoin is a proposed digital-document network for registering technical PDFs, recording their versions and transfers, and linking derivative documents to earlier documents. The design may include token-based transfers and network appraisal. These functions are separate: storing a PDF is not the same as recording a token, custodying a token, granting a license, or estimating a price.

## 2. Document registration and provenance

When a PDF is registered, the platform assigns it a document ID and records available metadata, such as title, category, version, submission time, and the submitting account. The record must distinguish information the submitter states from information the platform has independently verified.

The platform calculates a cryptographic hash from the exact PDF and records the hash separately. The hash is a compact fingerprint of that file. To verify a copy, the system calculates its hash again and compares it with the recorded hash. A match supports that the file is identical to the registered version; a mismatch shows that the files differ. It does not by itself establish why they differ or whether the change was authorized.

Each revised or derivative PDF receives a new hash and a link to the earlier registered file. The platform can therefore show its recorded version tree: which registered file a later file refers to, which account submitted each version, and which token transfers it recorded. This is a tamper-evident history of platform records, not proof that the submitter created or legally owns the work. A hash verifies file integrity, not authorship, truth, quality, or rights. [1] [2]

## 3. File storage and availability

The ledger may store document IDs, hashes, version links, and transfer records. Full PDFs should be hosted separately, because blockchain records and file hosting are different functions. IPFS can address a file by its content, helping confirm that retrieved data matches a particular fingerprint. But content addressing does not guarantee that anyone continues to host the file. The platform needs a defined storage, backup, and availability plan. [2]

If documents are confidential, the platform should not put them on a public network without considering access controls. A hash does not conceal a PDF that is publicly available, nor does it control who can download or copy the file.

## 4. Tokens, custody, and transfer

A Deltacoin token may point to a registered document and record the token's holder or controller under the network rules. Transferring a token changes the network record. It does not itself move the PDF file or grant copyright, patent rights, manufacturing permission, or other legal rights.

Token custody is another separate function. A custodian safeguards or controls the cryptographic keys for supported assets. A custodian does not automatically validate the PDF, verify the author's identity, keep the PDF available, appraise its technical value, or decide what license applies.

Institutional providers illustrate the custody function: Coinbase Prime describes custody for supported digital assets; Fidelity Digital Assets offers custody and trading; and BNY describes digital-asset custody and related services. Their public materials do not establish that they support Deltacoin's proposed token or document model. Any integration would require explicit support for the chosen blockchain, token standard, and operating model. [3] [4] [5]

The network should specify whether users control their own keys, use a third-party custodian, or can choose either. It should also define recovery and security procedures. A custodian's technical ability to hold a token does not, by itself, determine the legal rights represented by the token.

## 5. Issuance and derivatives

Deltacoin's issuance rules define how a registered PDF becomes associated with a token, how many tokens may be issued, and what the token represents within the network. A sub-coin may be created for a revised or derivative document. Its record should identify its parent document, the new file's hash, the submitter, and any claimed license or permission to build on the source document.

The parent link shows the relationship recorded by the platform. It does not establish that the derivative is technically correct, legally authorized, or more valuable. Where derivative creation depends on permission, the platform should record the applicable permission or license reference.

## 6. Rights and user terms

The platform should state separately: (a) what content and account information it collects; (b) what use license, if any, the submitter grants the platform for hosting, displaying, processing, or distributing the PDF; and (c) what rights or permissions a token buyer receives. Acceptance of platform terms does not automatically mean that the user transfers ownership of the PDF or personal information. The scope of a license depends on its wording and applicable law.

WIPO explains that buying an NFT does not generally transfer copyright by itself. That is a useful warning for Deltacoin: a token record and a license are distinct. The platform should state the permitted uses—such as viewing, modifying, manufacturing, or commercial distribution—rather than suggesting that token transfer alone provides those rights. [1]

## 7. Appraisal and price information

Software or AI may check whether a PDF follows the required format, compare declared specifications with benchmarks, find similar registered documents, and flag possible inconsistencies. The platform may publish a score or suggested comparison based on disclosed criteria.

That score is an output of the platform's chosen checks. It is not, by itself, proof that a design is safe, accurate, legally usable, useful to a buyer, in demand, or worth a particular sale price. A price still depends on what buyers and sellers are willing to trade, relevant usage rights, alternatives, and market activity. The platform should show its criteria and evidence, state uncertainty, and provide a way to correct errors. “Utility-based value” should be presented as a goal or measurement approach, not as an objective fact established by an algorithm.

## 8. Institutional examples and what they mean

BlackRock's BUIDL fund illustrates multiple roles, not one all-purpose provider: BlackRock is the fund's investment manager; Securitize acts as transfer agent and tokenization platform; and BNY custodies the fund's underlying assets and serves as administrator. The token represents an interest in a fund, subject to the fund's terms and eligibility rules. It is not merely a tokenized document fingerprint. [6]

Franklin Templeton's BENJI is a separate example. Franklin says each BENJI token represents a share in its OnChain U.S. Government Money Fund and that its transfer agent maintains the official ownership record through Franklin's proprietary Benji platform, using public blockchains for transaction activity. Franklin's own description does not identify Securitize as the platform for BENJI. [7]

These cases show that tokenization can divide responsibilities among an asset manager, transfer agent, token platform, custodian, administrator, and blockchain network. They do not establish that these providers would support Deltacoin, or that fund-share structures apply to technical-document tokens.

## 9. Network governance and audit

Deltacoin should define who may register documents, verify identities or claims, set appraisal criteria, issue tokens, update software, pause activity, and resolve disputes. The platform should record what its audits check. For example, file-hash checks test whether a file matches a recorded version; metadata checks test whether required fields are present; neither proves the content is true or that its author owns it.

If the system is intended to be decentralized, its technical design should explain which decisions are distributed among participants and which remain under an operator's control. A blockchain alone does not make document review, storage, appraisal, or governance decentralized.

## 10. Practical first version

A first test can use one document category, a document registry, hashes, version links, explicit licenses, ordinary payment, and a small user group. The test should measure whether users can identify documents, retrieve files, understand permissions, review derivatives, and agree on useful comparisons or prices. Add custody services, tokens, or automated appraisal only when the test shows that each function solves a real user problem.

## References

[1]: https://www.wipo.int/en/web/wipo-magazine/articles/non-fungible-tokens-nfts-and-copyright-42365 "WIPO: Non-fungible tokens and copyright"
[2]: https://docs.ipfs.tech/how-to/best-practices-for-nft-data/ "IPFS: Best Practices for Storing NFT Data"
[3]: https://www.coinbase.com/prime/custody "Coinbase Prime: Custody"
[4]: https://www.fidelitydigitalassets.com/trading-custody "Fidelity Digital Assets: Custody and Trading"
[5]: https://www.bny.com/corporate/global/en/solutions/platforms/digital-assets.html "BNY: Digital Assets Solutions"
[6]: https://securitize.io/learn/press/blackrock-launches-first-tokenized-fund-buidl-on-the-ethereum-network "Securitize: BlackRock Launches Its First Tokenized Fund BUIDL"
[7]: https://digitalassets.franklintempleton.com/benji/ "Franklin Templeton: BENJI and the Benji Platform"