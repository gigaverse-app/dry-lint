# Changelog

## [1.26.0](https://github.com/gigaverse-app/dry-lint/compare/v1.25.1...v1.26.0) (2026-12-21)


### Features

* **sweep:** resume scheduled audits and record cleanup in one pass ([#257](https://github.com/gigaverse-app/dry-lint/issues/257)) ([32b4e86](https://github.com/gigaverse-app/dry-lint/commit/32b4e86b01a99ce2cbc88944af8c80b19fe96bb0))


### Performance Improvements

* **discovery:** avoid redundant indexes and schema audits on unchanged inputs ([#254](https://github.com/gigaverse-app/dry-lint/issues/254)) ([d1705a2](https://github.com/gigaverse-app/dry-lint/commit/d1705a2ebc32c615b1c8146380c9b6f473a017de))

## [1.25.1](https://github.com/gigaverse-app/dry-lint/compare/v1.25.0...v1.25.1) (2026-11-30)


### Bug Fixes

* **action:** say why a check could not finish, naming the failed judge and the provider error ([2acd6c1](https://github.com/gigaverse-app/dry-lint/commit/2acd6c1658d5875269dfcc62b0dc92979de39c95))
* **action:** say why a check could not finish, naming the failed judge and the provider error ([c985ed3](https://github.com/gigaverse-app/dry-lint/commit/c985ed31bba4a1a99a29c453fd85af0601ccbff0))
* **sticky:** distinguish previous findings awaiting recheck ([#250](https://github.com/gigaverse-app/dry-lint/issues/250)) ([0fe9e2d](https://github.com/gigaverse-app/dry-lint/commit/0fe9e2d508024610b706318b90acec4eede0d280))

## [1.25.0](https://github.com/gigaverse-app/dry-lint/compare/v1.24.0...v1.25.0) (2026-11-27)


### Features

* **blocks:** report each repetition once, largest saving first ([#248](https://github.com/gigaverse-app/dry-lint/issues/248)) ([0e4b475](https://github.com/gigaverse-app/dry-lint/commit/0e4b4750aee43226308fdf4f78bd9fb97bf9d91e))

## [1.24.0](https://github.com/gigaverse-app/dry-lint/compare/v1.23.0...v1.24.0) (2026-11-27)


### Features

* rank independent Lean rewrite families by rule concentration ([#246](https://github.com/gigaverse-app/dry-lint/issues/246)) ([43f8cdc](https://github.com/gigaverse-app/dry-lint/commit/43f8cdc721f3b461b97ac90880646933bf485726))

## [1.23.0](https://github.com/gigaverse-app/dry-lint/compare/v1.22.0...v1.23.0) (2026-11-27)


### Features

* find Lean rewrite bundles shared across proofs ([#244](https://github.com/gigaverse-app/dry-lint/issues/244)) ([b99dfea](https://github.com/gigaverse-app/dry-lint/commit/b99dfead5b590290f478a06f203eea9e2d26a613))

## [1.22.0](https://github.com/gigaverse-app/dry-lint/compare/v1.21.0...v1.22.0) (2026-11-27)


### Features

* **blocks:** report exact copies with --max-gap-lines, and a one-line group once ([#237](https://github.com/gigaverse-app/dry-lint/issues/237)) ([0585b18](https://github.com/gigaverse-app/dry-lint/commit/0585b1828e1539ddb605910b7619c6ed4ff0eb99))
* **cli:** explain a pair that scan --include-same-file reported ([#239](https://github.com/gigaverse-app/dry-lint/issues/239)) ([aa0d787](https://github.com/gigaverse-app/dry-lint/commit/aa0d787beb0fdf961173832e76c973b54f836031))
* **lean:** include private proofs, large families and cited types in the reference commands ([#238](https://github.com/gigaverse-app/dry-lint/issues/238)) ([7adc5f8](https://github.com/gigaverse-app/dry-lint/commit/7adc5f8f11f67c66615aed5d32e7f2e9ed8445d7))
* **lean:** rank upstream replacements per file and leave out ones a diff already removes ([#243](https://github.com/gigaverse-app/dry-lint/issues/243)) ([0c44db8](https://github.com/gigaverse-app/dry-lint/commit/0c44db8c0e61ef5ae674975dcbb0ca23e9e16cf3))
* **scripts:** count every simp only list in the rewrite ranking ([#241](https://github.com/gigaverse-app/dry-lint/issues/241)) ([5e1613c](https://github.com/gigaverse-app/dry-lint/commit/5e1613c138647fecc287d351495a13014978a94b))


### Bug Fixes

* **scripts:** match the import audit to scan paths, and flag a truncated scan ([#240](https://github.com/gigaverse-app/dry-lint/issues/240)) ([bfb42b3](https://github.com/gigaverse-app/dry-lint/commit/bfb42b3fb038847bcf9f41dafcbeeb683e1c5493))

## [1.21.0](https://github.com/gigaverse-app/dry-lint/compare/v1.20.0...v1.21.0) (2026-11-27)


### Features

* **cli:** find lines repeated inside functions in every language ([#233](https://github.com/gigaverse-app/dry-lint/issues/233)) ([e83e422](https://github.com/gigaverse-app/dry-lint/commit/e83e4221b9a98cea63a1dd5cce41d05fc96666aa))
* **lean:** find families of repeated record constructions ([#236](https://github.com/gigaverse-app/dry-lint/issues/236)) ([f07ea30](https://github.com/gigaverse-app/dry-lint/commit/f07ea3047c88759a9456f580272e889b8427bffb))


### Documentation

* add the mathematical engineering case study on the Riemann Hypothesis proof ([#235](https://github.com/gigaverse-app/dry-lint/issues/235)) ([dc17a39](https://github.com/gigaverse-app/dry-lint/commit/dc17a39c550b0fc72e99c54516fb5dfdb8c681ae))

## [1.20.0](https://github.com/gigaverse-app/dry-lint/compare/v1.19.0...v1.20.0) (2026-11-27)


### Features

* rank Lean proofs by repeated simp rules ([#227](https://github.com/gigaverse-app/dry-lint/issues/227)) ([06867a3](https://github.com/gigaverse-app/dry-lint/commit/06867a3241a344f98f7eb1979bc47fce9d88f402))

## [1.19.0](https://github.com/gigaverse-app/dry-lint/compare/v1.18.0...v1.19.0) (2026-11-27)


### Features

* **lean:** find repeated reference sequences within proofs ([#225](https://github.com/gigaverse-app/dry-lint/issues/225)) ([723981c](https://github.com/gigaverse-app/dry-lint/commit/723981c510873e2a90e87fcf43354bb3bcf2b905))
* **lean:** validate strict scans against what the extractor reads ([#230](https://github.com/gigaverse-app/dry-lint/issues/230)) ([fc3197c](https://github.com/gigaverse-app/dry-lint/commit/fc3197c1bed7c8930563d438b36fa800dd7a758f))


### Performance Improvements

* **index:** stop walking postings once no unseen document can reach the floor ([#228](https://github.com/gigaverse-app/dry-lint/issues/228)) ([92745d4](https://github.com/gigaverse-app/dry-lint/commit/92745d48c6e4aa1e17343c31aad18587ad66568d))

## [1.18.0](https://github.com/gigaverse-app/dry-lint/compare/v1.17.1...v1.18.0) (2026-11-27)


### Features

* **lean:** align compiler references across proof families ([f81fc81](https://github.com/gigaverse-app/dry-lint/commit/f81fc810cd5c57b0c6f8229de0accef7b211e464))

## [1.17.1](https://github.com/gigaverse-app/dry-lint/compare/v1.17.0...v1.17.1) (2026-11-27)


### Bug Fixes

* **lean:** read declarations from command boundaries in the source ([#219](https://github.com/gigaverse-app/dry-lint/issues/219)) ([01d8b02](https://github.com/gigaverse-app/dry-lint/commit/01d8b02256ccb5768b6a69c99577bef4938f0ee9))
* **lean:** read proof blocks from the source layout ([#222](https://github.com/gigaverse-app/dry-lint/issues/222)) ([4aa559e](https://github.com/gigaverse-app/dry-lint/commit/4aa559e78edd3c699119bb4257d0bc4b5fd62db1))

## [1.17.0](https://github.com/gigaverse-app/dry-lint/compare/v1.16.0...v1.17.0) (2026-11-27)


### Features

* **cli:** focus scans and explain same-file pairs ([ade9692](https://github.com/gigaverse-app/dry-lint/commit/ade969206a3395c624beb110c116e53f6c9fbb5e))

## [1.16.0](https://github.com/gigaverse-app/dry-lint/compare/v1.15.1...v1.16.0) (2026-11-27)


### Features

* **lean:** recover bounded declarations with unsupported syntax ([a6fcd42](https://github.com/gigaverse-app/dry-lint/commit/a6fcd42c30c3cff899aa36fee6fc4e70976d79e2))

## [1.15.1](https://github.com/gigaverse-app/dry-lint/compare/v1.15.0...v1.15.1) (2026-11-26)


### Bug Fixes

* **cli:** preserve Lean symbols in redirected reports ([#211](https://github.com/gigaverse-app/dry-lint/issues/211)) ([969340f](https://github.com/gigaverse-app/dry-lint/commit/969340f51a64406ff37d7a3510d274b47676260d))

## [1.15.0](https://github.com/gigaverse-app/dry-lint/compare/v1.14.0...v1.15.0) (2026-11-26)


### Features

* **lean:** find repeated proof fragments ([#207](https://github.com/gigaverse-app/dry-lint/issues/207)) ([c067884](https://github.com/gigaverse-app/dry-lint/commit/c067884838187a0b7ffcc8b704bef0b389e94d7c))
* **lean:** prioritize longer repeated proof blocks ([#210](https://github.com/gigaverse-app/dry-lint/issues/210)) ([381d941](https://github.com/gigaverse-app/dry-lint/commit/381d9418972bb2ea3fb529a4ee41d7617aa62fca))

## [1.14.0](https://github.com/gigaverse-app/dry-lint/compare/v1.13.0...v1.14.0) (2026-11-26)


### Features

* **scan:** find look-alikes within a source file ([#204](https://github.com/gigaverse-app/dry-lint/issues/204)) ([e82c15d](https://github.com/gigaverse-app/dry-lint/commit/e82c15d8fa30450d5302420a5592706ccae16d53))
* **scan:** include same-file comparisons on request ([#205](https://github.com/gigaverse-app/dry-lint/issues/205)) ([74a7f4f](https://github.com/gigaverse-app/dry-lint/commit/74a7f4f8f448c9b08457700aedbd8cab00590868))
* **scan:** select extractors without editing repository config ([069392f](https://github.com/gigaverse-app/dry-lint/commit/069392f778ac9ad2bba77018f2add5dd61c821bc))


### Bug Fixes

* **lean:** compare complete string literals ([#202](https://github.com/gigaverse-app/dry-lint/issues/202)) ([3ef9118](https://github.com/gigaverse-app/dry-lint/commit/3ef9118b928d8c0e4ca8f44ca47610495ee20fea))

## [1.13.0](https://github.com/gigaverse-app/dry-lint/compare/v1.12.0...v1.13.0) (2026-11-26)


### Features

* detect similar Lean 4 definitions and proofs ([#201](https://github.com/gigaverse-app/dry-lint/issues/201)) ([0cf7576](https://github.com/gigaverse-app/dry-lint/commit/0cf7576db09738dd63ae755d2173a47d75c66d8e))


### Bug Fixes

* **encoding:** decode every text read and git call as UTF-8 on every platform ([#199](https://github.com/gigaverse-app/dry-lint/issues/199)) ([fccd57a](https://github.com/gigaverse-app/dry-lint/commit/fccd57a71968f61953760c215970cbe2ac804328))

## [1.12.0](https://github.com/gigaverse-app/dry-lint/compare/v1.11.0...v1.12.0) (2026-11-12)


### Features

* **config:** store reviewed exceptions in .dry-lint ([#195](https://github.com/gigaverse-app/dry-lint/issues/195)) ([fee7710](https://github.com/gigaverse-app/dry-lint/commit/fee77107fe42c810c5c43fe70e3d036eb953055c))
* **luau:** add an opt-in Luau (Roblox) extractor ([6e8c14b](https://github.com/gigaverse-app/dry-lint/commit/6e8c14b74f2d92187c90343616119da065a23ce6))
* **luau:** detect record and table model shapes ([016d733](https://github.com/gigaverse-app/dry-lint/commit/016d733ed74bc79c8d7dfda9e4375f1dbb99d08e))
* **luau:** detect record and table model shapes ([625ea0b](https://github.com/gigaverse-app/dry-lint/commit/625ea0b8e876b089f0b70987888a1994f0011126))


### Bug Fixes

* **ci:** validate fork detection mode in self-check ([5b920ad](https://github.com/gigaverse-app/dry-lint/commit/5b920ad8d3dbe06ede051edf1c253b069c37affe))
* **luau:** exclude reused function references from model shapes ([887f2dc](https://github.com/gigaverse-app/dry-lint/commit/887f2dcec85d5d69f8499442ca9df97a13a19a4f))
* **luau:** preserve runtime syntax and conservative call facts ([81f3f48](https://github.com/gigaverse-app/dry-lint/commit/81f3f485d8e5dd889546cfe57e606097dd8b14aa))
* **luau:** resolve static member identities through parser nodes ([f43a5a8](https://github.com/gigaverse-app/dry-lint/commit/f43a5a8c22f5539cb66e7b75dc0190b8e2e2eeaf))
* **luau:** resolve static member identities through parser nodes ([3cfec3d](https://github.com/gigaverse-app/dry-lint/commit/3cfec3d4a569f159db75aff0ae1d9c47a93f89fe))


### Documentation

* **luau:** record final packaged probe and merged base ([05093c8](https://github.com/gigaverse-app/dry-lint/commit/05093c88764d6884dc5cdaabfbab39017796eb42))
* **readme:** highlight Python TypeScript and Lua support ([65efdba](https://github.com/gigaverse-app/dry-lint/commit/65efdbae84fc689a009445e1fb00444d4e3ae9df))

## [1.11.0](https://github.com/gigaverse-app/dry-lint/compare/v1.10.0...v1.11.0) (2026-11-11)


### Features

* **judges:** balanced judges in a schema, thinking first, with the rules cached ([4fd79af](https://github.com/gigaverse-app/dry-lint/commit/4fd79af00b5d40994787f51693d7961779b2ecc1))
* **judge:** the balanced judge lists how two copies behave differently ([#192](https://github.com/gigaverse-app/dry-lint/issues/192)) ([e0580bc](https://github.com/gigaverse-app/dry-lint/commit/e0580bc2e9d9cfa45f95a33a78e03a3496cf03c1))


### Documentation

* **research:** a research program, and an honest status for each merged study ([#190](https://github.com/gigaverse-app/dry-lint/issues/190)) ([9bcb4f9](https://github.com/gigaverse-app/dry-lint/commit/9bcb4f9ae68e6e8a6ad10b2d5daa1f2ed82c6d53))
* **research:** family judging finds more and is not yet precise enough ([#188](https://github.com/gigaverse-app/dry-lint/issues/188)) ([9e98c9c](https://github.com/gigaverse-app/dry-lint/commit/9e98c9c7ec6b5f090fb6074ddff71cdc33428cfb))
* **research:** grouped pair questions are cheaper and less precise ([#189](https://github.com/gigaverse-app/dry-lint/issues/189)) ([4250c02](https://github.com/gigaverse-app/dry-lint/commit/4250c0218172e066ec57fb200eb932126b556db9))
* **research:** rate the earlier studies, and log the first program results ([#193](https://github.com/gigaverse-app/dry-lint/issues/193)) ([9821453](https://github.com/gigaverse-app/dry-lint/commit/98214538a6539085f32d1fdc5820589b7192832c))

## [1.10.0](https://github.com/gigaverse-app/dry-lint/compare/v1.9.3...v1.10.0) (2026-11-11)


### Features

* **discovery:** explore 30 pairs a push instead of 10 ([8d3b2b4](https://github.com/gigaverse-app/dry-lint/commit/8d3b2b4d24b6ecc2dd52dd2562730296b6eca66f))
* **discovery:** explore 30 pairs a push instead of 10 ([6f0c0da](https://github.com/gigaverse-app/dry-lint/commit/6f0c0da8fbb0c90be3087ecf80de2a5abd76824b))
* **judges:** a LangChain judge that answers in a prompt-quality schema, and balanced-structured ([e4ff574](https://github.com/gigaverse-app/dry-lint/commit/e4ff57419391e36e8b2df31d14f3384b29945578))
* **judges:** a LangChain judge that answers in a schema, and balanced-structured ([4051456](https://github.com/gigaverse-app/dry-lint/commit/40514567945e2b0d0da5583a4bfecbebcce8cf47))
* **judges:** spell the verdict schema out: enums, descriptions and a score rubric ([74d9d29](https://github.com/gigaverse-app/dry-lint/commit/74d9d29077f0af5e58490389d579a525d9f9127a))


### Bug Fixes

* **discovery:** identify detached GitHub Actions campaigns ([#186](https://github.com/gigaverse-app/dry-lint/issues/186)) ([7cdbecf](https://github.com/gigaverse-app/dry-lint/commit/7cdbecfab7d60e27719f080907b19eb55fc0dd86))
* **judging:** settle a batch before refusing the next pair for budget ([#178](https://github.com/gigaverse-app/dry-lint/issues/178)) ([49d34a9](https://github.com/gigaverse-app/dry-lint/commit/49d34a9874d8c5398a70591fc0d6d4a0da12e36d))


### Documentation

* **judges:** name the structured mode and the baseline it was measured against ([47d0181](https://github.com/gigaverse-app/dry-lint/commit/47d018143cc2d41d8d4a039f824c9f6494c15dda))

## [1.9.3](https://github.com/gigaverse-app/dry-lint/compare/v1.9.2...v1.9.3) (2026-11-10)


### Bug Fixes

* **judging:** judge pairs in parallel and treat spent caps as budget gaps ([#176](https://github.com/gigaverse-app/dry-lint/issues/176)) ([47edbb8](https://github.com/gigaverse-app/dry-lint/commit/47edbb83e54309f8586604cfa0b129123ee354cc))

## [1.9.2](https://github.com/gigaverse-app/dry-lint/compare/v1.9.1...v1.9.2) (2026-11-09)


### Bug Fixes

* **ci:** let a republish dispatch reach the publish job ([#173](https://github.com/gigaverse-app/dry-lint/issues/173)) ([be65539](https://github.com/gigaverse-app/dry-lint/commit/be655398b29734bc5391fdf2385172847cc12dd5))
* **ci:** move the release workflow off its wedged concurrency group ([#172](https://github.com/gigaverse-app/dry-lint/issues/172)) ([f9490fd](https://github.com/gigaverse-app/dry-lint/commit/f9490fddd0617055e98cd4a241009d7c3de449f6))

## [1.9.1](https://github.com/gigaverse-app/dry-lint/compare/v1.9.0...v1.9.1) (2026-11-09)


### Bug Fixes

* **accounting:** verify source removal before retiring baseline debt ([46ce402](https://github.com/gigaverse-app/dry-lint/commit/46ce4026354a2f43e226104654738340f4e56694))
* **baseline:** preserve debt and schema compatibility during migration ([c58c739](https://github.com/gigaverse-app/dry-lint/commit/c58c7394ea87995d0303ed1e6e6141b81d76d888))
* **baseline:** preserve migration evidence and verify cleanup ([f4790d8](https://github.com/gigaverse-app/dry-lint/commit/f4790d83e54c5cc782153f8f81a85435cd7c3ab3))
* preserve baseline ownership and update regression contracts ([2c89837](https://github.com/gigaverse-app/dry-lint/commit/2c89837cb96d94130a4ae098a924c48f267c4a7f))
* use balanced function review and report cleanup honestly ([6acb9cc](https://github.com/gigaverse-app/dry-lint/commit/6acb9cc44770feca663cc69982e8e8da0be18300))
* use balanced function review and stop crediting missing findings as cleanup ([b199bd3](https://github.com/gigaverse-app/dry-lint/commit/b199bd39e70dcbf0d7bd0ea10ab2b50c5a5d06ef))

## [1.9.0](https://github.com/gigaverse-app/dry-lint/compare/v1.8.1...v1.9.0) (2026-11-09)


### Features

* **audit:** ship the audit as a reusable workflow adopters call ([a7ae8d7](https://github.com/gigaverse-app/dry-lint/commit/a7ae8d7743b9336fdf615ddaded3660e2c5164ee))
* **audit:** ship the audit as a reusable workflow adopters call ([5c2149c](https://github.com/gigaverse-app/dry-lint/commit/5c2149c6ec000b8b5cd26d058f34eb61f323555c))


### Bug Fixes

* agent setup round 4, from a fourth adoption trial ([#160](https://github.com/gigaverse-app/dry-lint/issues/160)) ([fa74823](https://github.com/gigaverse-app/dry-lint/commit/fa74823078c41e036294600ada40c8dd059dd083))

## [1.8.1](https://github.com/gigaverse-app/dry-lint/compare/v1.8.0...v1.8.1) (2026-11-09)


### Bug Fixes

* agent setup round 3, from a third adoption trial ([#159](https://github.com/gigaverse-app/dry-lint/issues/159)) ([df09e2a](https://github.com/gigaverse-app/dry-lint/commit/df09e2ac62ecfecfcfa112717cedde37706fcfe8))
* **discovery:** settle a reservation once; lock the campaign ledger with a Quint contract ([#157](https://github.com/gigaverse-app/dry-lint/issues/157)) ([5ee2f75](https://github.com/gigaverse-app/dry-lint/commit/5ee2f75dd13584cd412f40d46c504310ba0a21e3))

## [1.8.0](https://github.com/gigaverse-app/dry-lint/compare/v1.7.1...v1.8.0) (2026-11-08)


### Features

* **families:** judge the repository's family backlog with scan ([#155](https://github.com/gigaverse-app/dry-lint/issues/155)) ([ecbb4f5](https://github.com/gigaverse-app/dry-lint/commit/ecbb4f51eb102357bc4a2334353b09cdb7f3580f))

## [1.7.1](https://github.com/gigaverse-app/dry-lint/compare/v1.7.0...v1.7.1) (2026-11-08)


### Bug Fixes

* count pattern-settled pairs in scan and derive the default branch without origin/HEAD ([#153](https://github.com/gigaverse-app/dry-lint/issues/153)) ([30ced2a](https://github.com/gigaverse-app/dry-lint/commit/30ced2a2e5f017533ecb7a086da7192b7d9499b8))

## [1.7.0](https://github.com/gigaverse-app/dry-lint/compare/v1.6.1...v1.7.0) (2026-11-08)


### Features

* **action:** opt-in share-goldens keeps merged pull requests' settled pairs for the benchmark ([#149](https://github.com/gigaverse-app/dry-lint/issues/149)) ([966c0a0](https://github.com/gigaverse-app/dry-lint/commit/966c0a085b85116de5e389f9340ba4f16a03a71c))
* one-prompt agent setup, and fixes from a real adoption trial ([#151](https://github.com/gigaverse-app/dry-lint/issues/151)) ([5d198bb](https://github.com/gigaverse-app/dry-lint/commit/5d198bbd024790e6859a4838b4d514b2f6d35385))

## [1.6.1](https://github.com/gigaverse-app/dry-lint/compare/v1.6.0...v1.6.1) (2026-11-08)


### Documentation

* explain why, add a first-run tutorial and one CI guide ([#145](https://github.com/gigaverse-app/dry-lint/issues/145)) ([efd85f3](https://github.com/gigaverse-app/dry-lint/commit/efd85f36292bf1ce71f5c66f8c954548a1f578ec))
* install the CLI from PyPI and show the PyPI version ([#144](https://github.com/gigaverse-app/dry-lint/issues/144)) ([d788dfc](https://github.com/gigaverse-app/dry-lint/commit/d788dfcfcacab11f965060f42640f0767ee73946))

## [1.6.0](https://github.com/gigaverse-app/dry-lint/compare/v1.5.0...v1.6.0) (2026-11-08)


### Features

* publish to PyPI and make the Dryer comparer optional ([#141](https://github.com/gigaverse-app/dry-lint/issues/141)) ([64122af](https://github.com/gigaverse-app/dry-lint/commit/64122af7552bcde9e93cfcaee1422fc5ed7180a5))


### Documentation

* publish the documentation on Read the Docs ([#142](https://github.com/gigaverse-app/dry-lint/issues/142)) ([91e6c57](https://github.com/gigaverse-app/dry-lint/commit/91e6c57e31c89d1fab53dfe397f0bd39636a89c6))

## [1.5.0](https://github.com/gigaverse-app/dry-lint/compare/v1.4.3...v1.5.0) (2026-11-06)


### Features

* **bench:** preserve corpus backgrounds and audit recall ([#100](https://github.com/gigaverse-app/dry-lint/issues/100)) ([fb15ecc](https://github.com/gigaverse-app/dry-lint/commit/fb15ecce4fdee244c03103948275c44e062fdd69))


### Bug Fixes

* **judging:** report spending-cap deferrals without failing checks ([#105](https://github.com/gigaverse-app/dry-lint/issues/105)) ([b3074f2](https://github.com/gigaverse-app/dry-lint/commit/b3074f20186b625e601eec0951c85c4a4133eaff))
* **reporting:** preserve model retirement history and portable links ([#102](https://github.com/gigaverse-app/dry-lint/issues/102)) ([44702d1](https://github.com/gigaverse-app/dry-lint/commit/44702d10e839eccd8cfc3e6027a402d475fa6081))


### Documentation

* correct the snapshot retrieval explanation ([#99](https://github.com/gigaverse-app/dry-lint/issues/99)) ([b74a622](https://github.com/gigaverse-app/dry-lint/commit/b74a6223b4b41b8bb881c445c86c2dba82d62dd2))
* use v1 throughout dry-lint adoption ([#96](https://github.com/gigaverse-app/dry-lint/issues/96)) ([c0e184b](https://github.com/gigaverse-app/dry-lint/commit/c0e184b538223c32e8ac24649b529e1e9b30a1f1))

## [1.4.3](https://github.com/gigaverse-app/dry-lint/compare/v1.4.2...v1.4.3) (2026-11-05)


### Bug Fixes

* **action:** surface failures and honor advisory severity ([#97](https://github.com/gigaverse-app/dry-lint/issues/97)) ([68beb41](https://github.com/gigaverse-app/dry-lint/commit/68beb41e56a92f33f0ff50ee5e54b36b3163366b))
* **judging:** fund affordable pairs after a budget gap ([#95](https://github.com/gigaverse-app/dry-lint/issues/95)) ([18934df](https://github.com/gigaverse-app/dry-lint/commit/18934df6c8e667c1bb503359c2ea9a7240c6544e))
* **reporting:** surface model review and debt across hooks and stickies ([e36e0f4](https://github.com/gigaverse-app/dry-lint/commit/e36e0f462ef0de55a791c3f066ab1636e67b119a))


### Documentation

* **adoption:** explain frequent pre-commit hook updates ([#98](https://github.com/gigaverse-app/dry-lint/issues/98)) ([ee57ea5](https://github.com/gigaverse-app/dry-lint/commit/ee57ea54b26e30f37c9f9fbb96c2c7ea6875c64d))
* capture pytest-selective cleanup impact and regression goldens ([#91](https://github.com/gigaverse-app/dry-lint/issues/91)) ([dfcb667](https://github.com/gigaverse-app/dry-lint/commit/dfcb667f30dda769102b396be662b7c147f7bb6a))

## [1.4.2](https://github.com/gigaverse-app/dry-lint/compare/v1.4.1...v1.4.2) (2026-11-05)


### Bug Fixes

* **audit:** preserve source identity and prepare model allowances ([914654e](https://github.com/gigaverse-app/dry-lint/commit/914654ee9e4f6597c06976c94923dc93fddefdbb))

## [1.4.1](https://github.com/gigaverse-app/dry-lint/compare/v1.4.0...v1.4.1) (2026-11-05)


### Bug Fixes

* **adoption:** honor reviewed feedback in full repository audits ([0319429](https://github.com/gigaverse-app/dry-lint/commit/0319429c2977cc6ca5a631c0317bfa1f990b06ea))
* exclude annotation metadata from schema families ([e18532f](https://github.com/gigaverse-app/dry-lint/commit/e18532f12186fb8142400e7d794a6d9866904766))
* exclude annotation metadata from schema families ([4c80f05](https://github.com/gigaverse-app/dry-lint/commit/4c80f0553288772e0aba488a438f15908cf1144b))
* invalidate indexes with obsolete schema family facts ([001b843](https://github.com/gigaverse-app/dry-lint/commit/001b843eaf01c04c12b9cf525508133d32192ee8))


### Documentation

* cover first-merge validation in the adoption playbook ([#88](https://github.com/gigaverse-app/dry-lint/issues/88)) ([8d7875d](https://github.com/gigaverse-app/dry-lint/commit/8d7875debf63143592f0702a8acffed75e386695))

## [1.4.0](https://github.com/gigaverse-app/dry-lint/compare/v1.3.1...v1.4.0) (2026-11-05)


### Features

* enable model review in PRs and staged checks ([a67d980](https://github.com/gigaverse-app/dry-lint/commit/a67d980cd9ce9c850ab0b052699a67b197d12b72))
* enforce adopter schema families and retire resolved model debt ([993c675](https://github.com/gigaverse-app/dry-lint/commit/993c675405a86ac108aaeccf6cf9238d61270b01))
* **models:** explore candidates with adopter ownership policies ([#81](https://github.com/gigaverse-app/dry-lint/issues/81)) ([acd6c69](https://github.com/gigaverse-app/dry-lint/commit/acd6c691daf600b409e4e4cfa1a205c82c23831c))
* run default model review with source-reviewed debt ratchets ([76d602a](https://github.com/gigaverse-app/dry-lint/commit/76d602a62ecb34443c358db5131b0347cd062285))


### Bug Fixes

* **github:** analyze the event head when merge refs advance ([b2f3b05](https://github.com/gigaverse-app/dry-lint/commit/b2f3b059efb976ceea29bad06d5096ed22940de5))
* **github:** analyze the event head when merge refs advance ([fb8d691](https://github.com/gigaverse-app/dry-lint/commit/fb8d69182d2ed0294f86381eed2492fa6bf1daf5))
* **github:** preserve configured storage across source snapshots ([b82b82e](https://github.com/gigaverse-app/dry-lint/commit/b82b82ec558400b1526f7e9c0d3db5b489b5acca))
* share ratchet validation and bind hook policies to staged source ([ffd94f1](https://github.com/gigaverse-app/dry-lint/commit/ffd94f1f0b4c58a3c075aa44a9eb0b018fcc008e))


### Documentation

* add full dry-lint adoption playbook ([aeb46e6](https://github.com/gigaverse-app/dry-lint/commit/aeb46e6af99a57c2f423a35236b45fe24c2370e1))
* clarify ratchet credit and shared worktree installation ([9a0e1fa](https://github.com/gigaverse-app/dry-lint/commit/9a0e1faf23ecb77e6f501f668259aa4d3ab93f86))
* define default model review adoption invariants ([aadadb7](https://github.com/gigaverse-app/dry-lint/commit/aadadb736f84d220b8cb5e9f20294982f4a11918))
* document and validate the full adoption playbook ([e9b3385](https://github.com/gigaverse-app/dry-lint/commit/e9b338598eed4e2cced1519142f86a8e363dc219))
* explain audit recovery and source-reviewed findings ([0e63ca3](https://github.com/gigaverse-app/dry-lint/commit/0e63ca3fef9b0048a721bf9277d6c4216fb694f8))

## [1.3.1](https://github.com/gigaverse-app/dry-lint/compare/v1.3.0...v1.3.1) (2026-11-05)


### Bug Fixes

* **baseline:** accept pre-context entries on their unchanged functions ([c26cdc8](https://github.com/gigaverse-app/dry-lint/commit/c26cdc8a6e725b66767aea8231fd05bf4165cf78))
* **baseline:** accept pre-context entries on their unchanged functions ([6fcdcbc](https://github.com/gigaverse-app/dry-lint/commit/6fcdcbc0e6d395f8521b328ad09fbe57b5c9da6d))

## [1.3.0](https://github.com/gigaverse-app/dry-lint/compare/v1.2.1...v1.3.0) (2026-11-05)


### Features

* **models:** detect duplicated model ownership ([#75](https://github.com/gigaverse-app/dry-lint/issues/75)) ([0176fb5](https://github.com/gigaverse-app/dry-lint/commit/0176fb5a8f1e5d08a0a63745d9925a53b77b9eb3))

## [1.2.1](https://github.com/gigaverse-app/dry-lint/compare/v1.2.0...v1.2.1) (2026-11-05)


### Bug Fixes

* **detector:** share language-aware relationship policy ([#73](https://github.com/gigaverse-app/dry-lint/issues/73)) ([b6b8db3](https://github.com/gigaverse-app/dry-lint/commit/b6b8db3aecbf0ea9bccaef5eced516415ccbfd83))
* **sign:** a repository's backlog sign shows only exact counts ([50faa6e](https://github.com/gigaverse-app/dry-lint/commit/50faa6e749595b265f07377cc1678f2113aa38f4))
* **sign:** a repository's backlog sign shows only exact counts ([1f770c7](https://github.com/gigaverse-app/dry-lint/commit/1f770c75da56721f6783db45ddde55eee213137f))

## [1.2.0](https://github.com/gigaverse-app/dry-lint/compare/v1.1.2...v1.2.0) (2026-11-05)


### Features

* **counter:** draw a repository's backlog band on its sign ([006986a](https://github.com/gigaverse-app/dry-lint/commit/006986a39848c0b394c18a3380ef0f28da843522))
* **sweep:** open the README block with the repository's counter sign ([422271f](https://github.com/gigaverse-app/dry-lint/commit/422271f76a1c75b8e2e8078daf7ba56f962acb5c))
* **sweep:** open the README block with the repository's counter sign and backlog ([c2aaabe](https://github.com/gigaverse-app/dry-lint/commit/c2aaabe3a313f61420697e46ed58f7c28baa4ae0))


### Bug Fixes

* hand unresolved judge pairs to coding agents ([9e6af1b](https://github.com/gigaverse-app/dry-lint/commit/9e6af1b20b914d7fbd1c97b6cca35a7b8299a64c))
* route budget-deferred judgments to coding-agent review ([59b8625](https://github.com/gigaverse-app/dry-lint/commit/59b8625e04827493cc38aabb69f8d2be1bc273dc))


### Documentation

* define coding-agent review for exhausted judge budgets ([155ee27](https://github.com/gigaverse-app/dry-lint/commit/155ee2770d00342c80ec5b136075b0f7778234e7))

## [1.1.2](https://github.com/gigaverse-app/dry-lint/compare/v1.1.1...v1.1.2) (2026-11-04)


### Bug Fixes

* **sticky:** group the comparison table by outcome and say who decided each pair ([3b9fe31](https://github.com/gigaverse-app/dry-lint/commit/3b9fe31ed6dceb29611df1e6c1398517e46ac00a))
* **sticky:** group the comparison table by outcome and say who decided each pair ([3744435](https://github.com/gigaverse-app/dry-lint/commit/3744435a88873db17e6fa326325f5ec20cd32d23))

## [1.1.1](https://github.com/gigaverse-app/dry-lint/compare/v1.1.0...v1.1.1) (2026-11-04)


### Bug Fixes

* **detector:** settle a self call between a class and its direct base as one calling the other ([1ab9870](https://github.com/gigaverse-app/dry-lint/commit/1ab9870b3436a78a44883b9fb58605745a1e11e1))
* name pairs by Owner.method and settle self calls across a subclass by rule ([959738b](https://github.com/gigaverse-app/dry-lint/commit/959738b746a78d86da9e21e7c101346e0f1becce))
* **report:** name each side of a pair as Owner.method in the sticky table and the fix advice ([e8ad605](https://github.com/gigaverse-app/dry-lint/commit/e8ad605729459b1258a57eedf2c710050c68f14d))

## [1.1.0](https://github.com/gigaverse-app/dry-lint/compare/v1.0.0...v1.1.0) (2026-11-04)


### Features

* **detector:** judge a reported pair's relatives so one change consolidates every copy ([7a2be3a](https://github.com/gigaverse-app/dry-lint/commit/7a2be3a673456ce44655b6fb46ec392ad477c12e))
* **detector:** propose the existing side's other copies as relatives of a reported pair ([396de2b](https://github.com/gigaverse-app/dry-lint/commit/396de2bb51ab96999b987ca48999967b0a2206dd))
* **report:** add public comparisons and private github links ([#59](https://github.com/gigaverse-app/dry-lint/issues/59)) ([2a47163](https://github.com/gigaverse-app/dry-lint/commit/2a471637d9570af24105045a071f243ecd08fcd4))
* **sticky:** credit accepted baseline pairs a pull request cleans up ([fad53f1](https://github.com/gigaverse-app/dry-lint/commit/fad53f14affb157c0f91c14615505a1bce1d25b8))
* **sticky:** credit accepted baseline pairs a pull request cleans up ([a5f31bb](https://github.com/gigaverse-app/dry-lint/commit/a5f31bb4d083e83476d3604774a34dcf763cc7bf))
* **sticky:** keep a cleared pair's push and document backlog credit ([61be8e9](https://github.com/gigaverse-app/dry-lint/commit/61be8e9f07fd1eccc1c0a49e7a0a31f655a17c6f))
* **viewer:** show called helpers and clarify reporting outcomes ([#62](https://github.com/gigaverse-app/dry-lint/issues/62)) ([59a535b](https://github.com/gigaverse-app/dry-lint/commit/59a535b97681f58bd08038c36bcf98aa54214a13))


### Bug Fixes

* **detector:** settle a subclass method's pair with the base method it overrides ([e61374b](https://github.com/gigaverse-app/dry-lint/commit/e61374b9e7d40a957078b89fc95a09faca78c39e))
* **report:** link the pull request's diff, never a commit compared with itself ([dbfbbde](https://github.com/gigaverse-app/dry-lint/commit/dbfbbde611d21fdf0df5464d8bbdecee3034537c))
* settle subclass overrides by rule, and show qualified names and a real diff range in the compare viewer ([9f35bcf](https://github.com/gigaverse-app/dry-lint/commit/9f35bcf6e881503df510e1fc7852a9af344c5420))
* **sticky:** do not credit a renamed copy as removed baseline debt ([9a1b4ea](https://github.com/gigaverse-app/dry-lint/commit/9a1b4ea0b488a84d53066b235dffa5a262302043))
* **viewer:** head each card with Owner.method, and show After only after a cleanup ([6e02f39](https://github.com/gigaverse-app/dry-lint/commit/6e02f39464875518b12c8f3ec4d80b7235611f80))


### Documentation

* **action:** describe the two-column view, qualified headers and the diff range ([3252a78](https://github.com/gigaverse-app/dry-lint/commit/3252a78a7d96cfdd30d3d1237b2e6fa766b18b64))

## [1.0.0](https://github.com/gigaverse-app/dry-lint/compare/v0.1.0...v1.0.0) (2026-11-04)


### Features

* **bench:** gold sets in TOML; the examples become readable ([0540342](https://github.com/gigaverse-app/dry-lint/commit/0540342fe22248aa23dfee658db4f5e01a22d2eb))
* **bench:** label a replay into a gold set and report what judging caught, missed and blocked ([0e8addd](https://github.com/gigaverse-app/dry-lint/commit/0e8addd9f5805e0ee7f9c8f9d449d1265a09642d))
* **bench:** label a replay's pairs into a gold set and report what judging caught ([4404f49](https://github.com/gigaverse-app/dry-lint/commit/4404f49b3ea65783bc13c1bb52440dd53719d7c1))
* **bench:** replay recent commits to show what check would have done ([ed69020](https://github.com/gigaverse-app/dry-lint/commit/ed690203c9e1675a4818fae54cf40c159f044617))
* **bench:** replay recent commits to show what check would have done ([8f9a8f8](https://github.com/gigaverse-app/dry-lint/commit/8f9a8f8a7acd0080f3d0895ef00c0d56e3c70843))
* **counter:** a global counter of duplicates kept out of codebases, and its README sign ([e7565d7](https://github.com/gigaverse-app/dry-lint/commit/e7565d7360ecb81c6c20e8e71b9e466a4f9b5996))
* **counter:** a global counter of duplicates kept out of codebases, and its README sign ([310dfc9](https://github.com/gigaverse-app/dry-lint/commit/310dfc9f864ad0a07d3e55fdf7ba9b3afc676d2a))
* **counter:** name repositories by a pseudonymous key, never by name ([7e6b35b](https://github.com/gigaverse-app/dry-lint/commit/7e6b35b83af1a15249f887cb23745fcde929fd69))
* **detectors:** add Dryer plugin and compare backend candidates ([0c81ef4](https://github.com/gigaverse-app/dry-lint/commit/0c81ef40c6db097a5b4ea6aac9d299bb67009475))
* **detectors:** add optional Dryer structural candidate source ([4b52223](https://github.com/gigaverse-app/dry-lint/commit/4b522230303dc4f7ffa3aeee8beced42fa4623f0))
* **discovery:** evaluate cheaper judging within protected PR budgets ([#41](https://github.com/gigaverse-app/dry-lint/issues/41)) ([a31c9ee](https://github.com/gigaverse-app/dry-lint/commit/a31c9ee911f4e3325e4c1aaf7b92d4f7c913b5fe))
* **discovery:** ship balanced exploration with cumulative budgets and reviewed feedback ([#45](https://github.com/gigaverse-app/dry-lint/issues/45)) ([3655bcb](https://github.com/gigaverse-app/dry-lint/commit/3655bcb6dbbe649a09df1cdaf71137b4a1b34fa9))
* **experiments:** explore budgeted duplication discovery over time ([#24](https://github.com/gigaverse-app/dry-lint/issues/24)) ([28b1040](https://github.com/gigaverse-app/dry-lint/commit/28b10403092e55564f6e098633bf2dd274695918))
* **experiments:** measure historical discovery with live judging ([9e59b18](https://github.com/gigaverse-app/dry-lint/commit/9e59b18823ba51c68c237fdbb062f46850d55bb5))
* **experiments:** replay PR history with metered live judgments ([33cba4f](https://github.com/gigaverse-app/dry-lint/commit/33cba4f7b08025df31f773acb28725a2084112ad))
* **hook:** judge staged code for the coding agent, with presets measured for it ([4b2a777](https://github.com/gigaverse-app/dry-lint/commit/4b2a777ba62a36dba981e4a636ab4d002fd36feb))
* **hook:** judge staged code for the coding agent, with presets measured for it ([cc97c88](https://github.com/gigaverse-app/dry-lint/commit/cc97c885a59f943bf3f9001b1b4286502198da74))
* **index:** reuse versioned function indexes across repositories ([bd01fab](https://github.com/gigaverse-app/dry-lint/commit/bd01fab5a1cee2ed500a2117589006e17224cf36))
* **index:** share versioned function snapshots across repositories ([c85b7a1](https://github.com/gigaverse-app/dry-lint/commit/c85b7a1fc7596257fd05e81e271dee8ae00e64f8))
* **judging:** add opt-in shared operations and protected replay budgets ([4d307af](https://github.com/gigaverse-app/dry-lint/commit/4d307afc2e9f45a507ae6b54381eecc8ef06aa67))
* **judging:** budget per pull request, subscriptions at list price, first judge's own bar ([3a649e6](https://github.com/gigaverse-app/dry-lint/commit/3a649e64f623739b627fe7f21f7147165db3173a))
* **judging:** detect shared operations with protected exploration ([9fa7b9f](https://github.com/gigaverse-app/dry-lint/commit/9fa7b9fc9a3e3466b0e0728f269b4ba4ec11dbad))
* **judging:** jev+opus within $0.04 a pull request; budget per PR across pushes ([f36aec9](https://github.com/gigaverse-app/dry-lint/commit/f36aec9f20009d136b9ac37db8c3b5c686e54572))
* **judging:** refine shared operation confidence and preserve replay evidence ([c2535be](https://github.com/gigaverse-app/dry-lint/commit/c2535bee29684607a47fa24ae27e57a601c8c248))
* **replay:** explain deferred exploration and baseline admission ([a50f547](https://github.com/gigaverse-app/dry-lint/commit/a50f5473514f08593b90f3c778f02067e973e122))
* **report:** a sticky comment that reads at a glance ([fc87426](https://github.com/gigaverse-app/dry-lint/commit/fc87426ab7dd0494d287fd17f413872cc8e44572))
* **report:** a sticky comment that reads at a glance ([02664fa](https://github.com/gigaverse-app/dry-lint/commit/02664fa35e83e8c89598482de7cdcd33b0474089))
* **report:** every sticky comment shows the bill; audit judging on real PRs ([83f7ae4](https://github.com/gigaverse-app/dry-lint/commit/83f7ae414b75ec01cd92fb7c185e89e562a81b2a))
* **reports:** improve sticky findings and accelerate Dryer scans ([#12](https://github.com/gigaverse-app/dry-lint/issues/12)) ([8fb5a53](https://github.com/gigaverse-app/dry-lint/commit/8fb5a53c47bfa74949678deacbd21fb0913fca54))
* **sticky:** a clean pull request gets a clean report ([603e36c](https://github.com/gigaverse-app/dry-lint/commit/603e36ce6903c668d236b6a3405b67b607cd426d))
* **sticky:** a clean pull request gets a clean report ([d6d5d8d](https://github.com/gigaverse-app/dry-lint/commit/d6d5d8d3d185b584a062d5ac91965d821b914458))
* **sticky:** a running account of what dry-lint cost and kept out of the codebase ([bbb0c3d](https://github.com/gigaverse-app/dry-lint/commit/bbb0c3d58c998721c654881c386bc324d6f0b68a))
* **sticky:** a running account of what dry-lint cost and kept out of the codebase ([f44f45c](https://github.com/gigaverse-app/dry-lint/commit/f44f45c4c10ef46e9d17f62956c445d78a743344))
* **sticky:** celebrate duplicate pairs cleaned up across commits ([#39](https://github.com/gigaverse-app/dry-lint/issues/39)) ([82ed97b](https://github.com/gigaverse-app/dry-lint/commit/82ed97b6e57f0a539d8d7041ce8351d6f7bb3220))
* **sticky:** condense reports into visual summaries and foldouts ([0e085e5](https://github.com/gigaverse-app/dry-lint/commit/0e085e524f890546b362413cf55a5a82572011ae))
* **sticky:** condense reports into visual summaries and foldouts ([cb0661a](https://github.com/gigaverse-app/dry-lint/commit/cb0661a9531df775dc1c9e04f85af3dfbe2c049b))
* **sweep:** add strict duplicate baselines and README progress ([e082e82](https://github.com/gigaverse-app/dry-lint/commit/e082e82d08e96fe7786f088429be7a572ee094e1))
* **sweep:** keep audits read-only and enforce complete assessments ([0f7e3e7](https://github.com/gigaverse-app/dry-lint/commit/0f7e3e75043a55f3a6e4d9aba2f8ec695211dd70))
* **sweep:** ratchet repository duplication and report cleanup progress ([1d507cc](https://github.com/gigaverse-app/dry-lint/commit/1d507cc1fd44c1c787992604e62b5893eae96c31))
* **typescript:** detect duplication in typescript and bun repositories ([2d2f476](https://github.com/gigaverse-app/dry-lint/commit/2d2f4762f4513c63182f3d110484a826d3623302))
* **typescript:** detect duplication in typescript and bun repositories ([b1b4bdd](https://github.com/gigaverse-app/dry-lint/commit/b1b4bdd46c6cac8d5a2009aa055c57faa1c0dec8))
* **workspaces:** detect duplication across repository checkouts ([#17](https://github.com/gigaverse-app/dry-lint/issues/17)) ([e3909db](https://github.com/gigaverse-app/dry-lint/commit/e3909dbcbe8a858c883568c42dfd90bd05544a3b))
* **workspaces:** judge source context and guide consolidation ([#21](https://github.com/gigaverse-app/dry-lint/issues/21)) ([b4f8823](https://github.com/gigaverse-app/dry-lint/commit/b4f882309762b9bf17bf951f94713660ea141ad8))


### Bug Fixes

* **accounting:** a failed scope settles nothing, and one job keeps one budget ([92caedc](https://github.com/gigaverse-app/dry-lint/commit/92caedcc4d61ab9be77e9184c30f01908df61bff))
* **action:** a consumer's uv settings never reach the locked install ([916949f](https://github.com/gigaverse-app/dry-lint/commit/916949f0f71b197af5837e5b53bac79ef74d8c7a))
* **action:** allow Python 3.14 repository parsing ([617f237](https://github.com/gigaverse-app/dry-lint/commit/617f2371654c748aa2018d048a6b2d9c18df116d))
* **action:** reuse setup and replace inherited fetch credentials ([7e0f130](https://github.com/gigaverse-app/dry-lint/commit/7e0f13068cb7c8cd90fbdc3df94706b241381309))
* **action:** simplify setup and isolate installs across platforms ([6d97dea](https://github.com/gigaverse-app/dry-lint/commit/6d97deae768c0949c74ba5c80c11b6c254ab1201))
* **action:** simplify setup and support portable isolated installs ([f9ce174](https://github.com/gigaverse-app/dry-lint/commit/f9ce174628d66cd487aa7e752f94ef5ed51aefbd))
* address runtime review of the versioned function index ([7f02d12](https://github.com/gigaverse-app/dry-lint/commit/7f02d12d3570c9314a74e0a1cefc136e86b1a60a))
* **ci:** analyze the actual pull request head in dogfood ([12dd51c](https://github.com/gigaverse-app/dry-lint/commit/12dd51caaa9a5ff3c8cc4354bee8c3865ac9eb81))
* **ci:** bound shallow fetches and publish one combined sticky ([6c5931a](https://github.com/gigaverse-app/dry-lint/commit/6c5931ab3f5f87791698970964221881a0aefd85))
* **ci:** keep checkouts shallow and publish one combined sticky ([e8845d0](https://github.com/gigaverse-app/dry-lint/commit/e8845d02c51d606b7f9a0a4b0153343c04214341))
* **ci:** use the published setup-uv release tag ([da06af2](https://github.com/gigaverse-app/dry-lint/commit/da06af2f32881bffbcc9ccaee246f1e210a31812))
* **cli:** preserve detector and failure threshold overrides on merge ([6d67e48](https://github.com/gigaverse-app/dry-lint/commit/6d67e48aa6b7c7ac72eefbc01735abe522fa0f17))
* **detector:** distinguish domain signals from framework look-alikes ([#6](https://github.com/gigaverse-app/dry-lint/issues/6)) ([1344627](https://github.com/gigaverse-app/dry-lint/commit/1344627f6f48f621d2e4d6ef219aa8da7c54fad9))
* **detector:** judge unproven delegation, re-judge changed separate pairs, skip idle peers ([cdfe485](https://github.com/gigaverse-app/dry-lint/commit/cdfe4859034976dc2327863b5f6fba3aca7e7168))
* **detector:** keep reuse candidates within language boundaries ([ed9eedc](https://github.com/gigaverse-app/dry-lint/commit/ed9eedca09e9505621e6a04033d5a8346093feba))
* **detector:** recover cross-file candidates and omit declaration stubs ([f49aa7a](https://github.com/gigaverse-app/dry-lint/commit/f49aa7a0ff440ffbea90b213e4ae4a9056021f14))
* **detector:** recover duplication candidates missed in backend scans ([9fcc870](https://github.com/gigaverse-app/dry-lint/commit/9fcc87008a44a5233758833083292c1c4395b6bc))
* **examples,counter:** safe example workflows, a pseudonymous counter, and judging for agents ([34fc455](https://github.com/gigaverse-app/dry-lint/commit/34fc45529ed5f44745988e1375e5374e288650c0))
* **examples:** workflows a label or a push to main cannot weaken ([ba4cd35](https://github.com/gigaverse-app/dry-lint/commit/ba4cd359f69f3b2abee042cb4797ccb772ee325a))
* **judging:** a cached first answer stands while a second opinion is unaffordable ([6ae722d](https://github.com/gigaverse-app/dry-lint/commit/6ae722da5a0646f01af7088707a6bf3e51f12b1f))
* **judging:** a failing second judge keeps Jev's answers; jev+opus on three more repositories; the bill on every comment ([40ad924](https://github.com/gigaverse-app/dry-lint/commit/40ad9246c00dd51eb10fb9deb9f1883c64ecf422))
* **judging:** a failing second judge keeps the first answers ([9fecdbc](https://github.com/gigaverse-app/dry-lint/commit/9fecdbc92187d3354e4ef0c1a8e76759dcd05796))
* **judging:** every push shows the pull request's bill, even with nothing new to judge ([97f65c9](https://github.com/gigaverse-app/dry-lint/commit/97f65c9c81605f8a117a38a40562a840cdf0a1f1))
* **judging:** every push shows the pull request's bill, even with nothing new to judge ([dbeab48](https://github.com/gigaverse-app/dry-lint/commit/dbeab482333de13e99d82e295e3447b31fb82959))
* **ledger,detector:** unknown-scope findings stay open; bare calls go to the judge ([d878c73](https://github.com/gigaverse-app/dry-lint/commit/d878c73e69f31f3479f4abf0e5ebc9cb6efe6e02))
* **ratchet:** prevent warning and label bypasses ([4719e9d](https://github.com/gigaverse-app/dry-lint/commit/4719e9dec997c6820ed43ca915ff7c69de7bce77))
* **readme:** show the counter in dark mode too, and inside its own section ([8e92988](https://github.com/gigaverse-app/dry-lint/commit/8e92988eea9d0bedb4a874bcc658ea82755e1ba2))
* **readme:** show the counter in dark mode too, and inside its own section ([f537c86](https://github.com/gigaverse-app/dry-lint/commit/f537c86a2bb854db5e0eddb3f4d0e60a56bf9c93))
* **replay:** each replayed commit gets the judging budget of its own check ([6c5eb10](https://github.com/gigaverse-app/dry-lint/commit/6c5eb10676966eee70c3dcf917640b6f2ef4ecfa))
* **replay:** give each replayed commit the judging budget of its own check ([700c12e](https://github.com/gigaverse-app/dry-lint/commit/700c12eecfe61a21237cbbb7221ed4f690ffbdca))
* **replay:** preserve diagnostics and report discovery tradeoffs ([ddbb0b8](https://github.com/gigaverse-app/dry-lint/commit/ddbb0b87ad484d6ea75f39b2f1b23e9aa1623a2b))
* **replay:** retain paid failures and continue independent diagnostics ([ea2b9a5](https://github.com/gigaverse-app/dry-lint/commit/ea2b9a5ddeff3fb7cacadd0ea74e84cf87c37400))
* **replay:** say what each check's budget was and how many reached it ([d09763b](https://github.com/gigaverse-app/dry-lint/commit/d09763b375e65667351d4c00a181714f639c7605))
* **report:** distinguish implementation pairs from changed functions ([233454c](https://github.com/gigaverse-app/dry-lint/commit/233454c22b2c9fe33e1cfd8bfee08b4cd82afb04))
* **report:** honor warning mode in comments and annotations ([03b9416](https://github.com/gigaverse-app/dry-lint/commit/03b9416b442c0d75b975015007ea2ca45b58bedf))
* **sticky:** the cleanup basket spans the comment without a scrollbar ([60731db](https://github.com/gigaverse-app/dry-lint/commit/60731db1b5622aad5cf6520019d30aef9386f794))
* **store:** reuse a verdict only where this judging would have given it ([d5bf0bb](https://github.com/gigaverse-app/dry-lint/commit/d5bf0bb55d832a07906a07d4d1bcbaeb4776d425))
* **store:** reuse a verdict only where this judging would have given it ([17085ae](https://github.com/gigaverse-app/dry-lint/commit/17085ae1f9e614034f4a28d96c90ab31da676036))
* **sweep:** reuse canonical validation and preserve paid replay accounting ([68ca6d8](https://github.com/gigaverse-app/dry-lint/commit/68ca6d835ed708300ba24077f434fb8b530c039f))
* unknown-scope ledger findings stay open; bare calls go to the judge ([da3dd8a](https://github.com/gigaverse-app/dry-lint/commit/da3dd8a8379fbe5b479296036f4207060672e016))


### Documentation

* **actions:** use major tags and dry-lint main ([3971dea](https://github.com/gigaverse-app/dry-lint/commit/3971dea226096f7917cca9da8045961408d50bb4))
* adopters bring their own keys, as a core invariant with guard tests ([0cf14cf](https://github.com/gigaverse-app/dry-lint/commit/0cf14cf867aba2578b04be8e9487d71efe7c8ef1))
* adopters bring their own keys, as a core invariant with guard tests ([c5a5b9a](https://github.com/gigaverse-app/dry-lint/commit/c5a5b9a0144887dc6f9feec12e43a02bfc70f741))
* **benchmark:** 30 public example pairs from the four gold sets ([efa749d](https://github.com/gigaverse-app/dry-lint/commit/efa749da0e7856fd5481f48cd2b867a006d6b39b))
* **benchmark:** 30 public example pairs, in a readable TOML gold file ([bdc6d2c](https://github.com/gigaverse-app/dry-lint/commit/bdc6d2c1adc393679449711cc437fc2734b50e38))
* **benchmark:** jev+opus on backend, web-app and mobile, within the budget ([fc2b3e4](https://github.com/gigaverse-app/dry-lint/commit/fc2b3e45d9209313501b0364bd754bd3b12e41da))
* **benchmark:** record synonym size and call-signal ablations ([ffc0a21](https://github.com/gigaverse-app/dry-lint/commit/ffc0a21ad4ff2cbeaa4cd2f6335eabe0011fd272))
* **branding:** use supplied hair-dryer mascot ([bf46852](https://github.com/gigaverse-app/dry-lint/commit/bf4685235606a5d14f94c48183ce26880cc90d47))
* **ci:** record shallow checkout and sticky validation ([ca41c44](https://github.com/gigaverse-app/dry-lint/commit/ca41c4401ba0d8c648ef9e3bfa1d5f517efeba84))
* core and plugins, the two CI jobs, file formats, plugin protocols, bench ([30ff6df](https://github.com/gigaverse-app/dry-lint/commit/30ff6dff65256827360c1561c2200a00a6cf9f35))
* define historical discovery and live judging protocol ([95c0701](https://github.com/gigaverse-app/dry-lint/commit/95c0701de057d07aa93a6b0377c3ce6f0463a5c8))
* define protected exploration validation protocol ([4e792bc](https://github.com/gigaverse-app/dry-lint/commit/4e792bc86bb4089ddb9df752cc45bf374543b012))
* detector research plan ([3b1c119](https://github.com/gigaverse-app/dry-lint/commit/3b1c11963bf378ce13f722022b6b0c035ce09322))
* **detectors:** define Dryer integration and comparison plan ([c06a0c0](https://github.com/gigaverse-app/dry-lint/commit/c06a0c04626e4d784f525baea31405162eb6e99f))
* **detectors:** finalize comparison on shared plugin pipeline ([41de364](https://github.com/gigaverse-app/dry-lint/commit/41de3641066e3b5e2f64edd90dd5a685606a2301))
* **detectors:** publish backend comparison and plugin usage ([430d8cb](https://github.com/gigaverse-app/dry-lint/commit/430d8cba0d6863695120aa107b672822c46da82d))
* **detectors:** refresh comparison against current native detector ([441c4e3](https://github.com/gigaverse-app/dry-lint/commit/441c4e343d0cb8e808030a4205291e6d07eb2513))
* **detectors:** refresh comparison against native version two ([97314d8](https://github.com/gigaverse-app/dry-lint/commit/97314d8f86cfd36a287dc3e639e43e8dc296b97d))
* judge for whoever reads the findings: people or coding agents ([68fce0a](https://github.com/gigaverse-app/dry-lint/commit/68fce0a1acd7274396961b419aec1de820ce24b3))
* judging within a budget of $0.04 a pull request ([74f87f5](https://github.com/gigaverse-app/dry-lint/commit/74f87f5485652585903283c48a6eb7787dac36b3))
* live bench of jev+opus ([acf8d48](https://github.com/gigaverse-app/dry-lint/commit/acf8d48eafcfe17a9700c0837a7ba1c0565c365a))
* publish paired judge and protected discovery measurements ([8c62ec8](https://github.com/gigaverse-app/dry-lint/commit/8c62ec8efb4722be27ad90face8fce58bfe4d033))
* refresh mascot and evaluate additional similarity signals ([f7f95bf](https://github.com/gigaverse-app/dry-lint/commit/f7f95bf68072c3a161b51399395cd027d5e0ac4c))
* research plan for the duplication detector ([a4afd1d](https://github.com/gigaverse-app/dry-lint/commit/a4afd1d075b32e887d638e231addbb52db7f531c))
* retrieval presets measured on 600 commits of four repositories ([76c28be](https://github.com/gigaverse-app/dry-lint/commit/76c28be2bb59057541a2edfb8a8b9a8d7932571f))
* **sweep:** define adoption and ratchet invariants ([0af8d2b](https://github.com/gigaverse-app/dry-lint/commit/0af8d2b348c6c7dd64a3e7cf43fe2452420630ba))
* **typescript:** clarify safe cache reuse and language boundaries ([55a220f](https://github.com/gigaverse-app/dry-lint/commit/55a220feee749df1f00ff8ec1f037a1a5ce4dfda))


### Continuous Integration

* **release:** release with release-please, starting at v1.0.0 ([6747741](https://github.com/gigaverse-app/dry-lint/commit/67477411c994a20ef3a31634522db35e9bf0fae9))
