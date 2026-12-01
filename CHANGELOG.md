# Changelog

## [1.1.0](https://github.com/AliNaveed01/agentgauge/compare/v1.0.0...v1.1.0) (2026-12-01)


### Features

* **cli:** add --noise to compare and report ([d48f35c](https://github.com/AliNaveed01/agentgauge/commit/d48f35c29e2d581a74d9b119207a1bd5c01ef3f9)), closes [#86](https://github.com/AliNaveed01/agentgauge/issues/86)
* **compare:** set aside cases that flip between repeat runs of the baseline ([18fc7d1](https://github.com/AliNaveed01/agentgauge/commit/18fc7d119e479918f39eb9637077a0755c7a47f4)), closes [#86](https://github.com/AliNaveed01/agentgauge/issues/86)


### Bug Fixes

* **compare:** word the noise sentence plainly for one or several repeats ([9ae9c91](https://github.com/AliNaveed01/agentgauge/commit/9ae9c91714c00f21d0e5a50eb16e6d891338ee53)), closes [#86](https://github.com/AliNaveed01/agentgauge/issues/86)


### Documentation

* **adr:** record how run-to-run noise is judged ([3211dfa](https://github.com/AliNaveed01/agentgauge/commit/3211dfa7d8c908da2813d6210353402614d3e40c)), closes [#86](https://github.com/AliNaveed01/agentgauge/issues/86)
* explain --noise in the regression guide ([5b7aca7](https://github.com/AliNaveed01/agentgauge/commit/5b7aca70dacd59b27e656a5a8cacd0aa6ba66f84)), closes [#86](https://github.com/AliNaveed01/agentgauge/issues/86)
* **readme:** mention --noise for agents that vary between runs ([22695bb](https://github.com/AliNaveed01/agentgauge/commit/22695bbac253a153109263660fde1fdb15044429)), closes [#86](https://github.com/AliNaveed01/agentgauge/issues/86)
* show --noise on real repeat runs ([4fd4a6d](https://github.com/AliNaveed01/agentgauge/commit/4fd4a6d57ad557b7a0f188ca28336a630a42aba6)), closes [#86](https://github.com/AliNaveed01/agentgauge/issues/86)

## [1.0.0](https://github.com/AliNaveed01/agentgauge/compare/v0.6.0...v1.0.0) (2026-11-30)


### Documentation

* add ADR 0022 on what 1.0 keeps stable ([27d735e](https://github.com/AliNaveed01/agentgauge/commit/27d735e60ae5ea4c5b69cab64f678e99d5250bb6)), closes [#81](https://github.com/AliNaveed01/agentgauge/issues/81)
* **examples:** pin the example workflow to v0.6.0 ([aca276c](https://github.com/AliNaveed01/agentgauge/commit/aca276c92bc9d2f72be87ae84684cb5e89dcf796)), closes [#81](https://github.com/AliNaveed01/agentgauge/issues/81)
* replace the pre-alpha status with the 1.0 stability policy ([639206d](https://github.com/AliNaveed01/agentgauge/commit/639206dae4bbab9615e84dd9f640d481544c48df)), closes [#81](https://github.com/AliNaveed01/agentgauge/issues/81)


### Build System

* mark the package as production/stable on PyPI ([bbd96eb](https://github.com/AliNaveed01/agentgauge/commit/bbd96ebb7ed88182d46d374904882a179def535f)), closes [#81](https://github.com/AliNaveed01/agentgauge/issues/81)

## [0.6.0](https://github.com/AliNaveed01/agentgauge/compare/v0.5.0...v0.6.0) (2026-11-23)


### Features

* **cli:** let run exit 1 when the pass rate is below --fail-under ([071ce14](https://github.com/AliNaveed01/agentgauge/commit/071ce142da5c0932c0ce7060c24ec615337ec947)), closes [#76](https://github.com/AliNaveed01/agentgauge/issues/76)
* **cli:** warn when every case in a run errored ([3a3f729](https://github.com/AliNaveed01/agentgauge/commit/3a3f729f189dc1e5503f9cda2290ea0ac2a7a45f)), closes [#76](https://github.com/AliNaveed01/agentgauge/issues/76)


### Documentation

* add ADR 0021 on gating run by its pass rate ([814504d](https://github.com/AliNaveed01/agentgauge/commit/814504d0e7636515fe0823ad39ac554ef1d316a4)), closes [#76](https://github.com/AliNaveed01/agentgauge/issues/76)
* document run --fail-under and the all-errored warning ([d57ab41](https://github.com/AliNaveed01/agentgauge/commit/d57ab4122dd27c05c51ea6e8166b702ff1980a2f)), closes [#76](https://github.com/AliNaveed01/agentgauge/issues/76)
* **examples:** pin the example workflow to v0.5.0 ([34295c8](https://github.com/AliNaveed01/agentgauge/commit/34295c84efc6ccf9384f55d81165b90a1203e8b6)), closes [#79](https://github.com/AliNaveed01/agentgauge/issues/79)
* record the trial of the action on real pull requests ([1e53a13](https://github.com/AliNaveed01/agentgauge/commit/1e53a1316be190da1ab5cdbe4363094e9197e691)), closes [#79](https://github.com/AliNaveed01/agentgauge/issues/79)
* say which release carries the action's Node fix ([79d1986](https://github.com/AliNaveed01/agentgauge/commit/79d19863d719e0004e395d518602307fb156c3f1)), closes [#79](https://github.com/AliNaveed01/agentgauge/issues/79)

## [0.5.0](https://github.com/AliNaveed01/agentgauge/compare/v0.4.0...v0.5.0) (2026-11-22)


### Features

* **examples:** add an order-support agent suite for a real model ([51fc47d](https://github.com/AliNaveed01/agentgauge/commit/51fc47dd24bb4e5d764304f9f51e8a950efa319a)), closes [#69](https://github.com/AliNaveed01/agentgauge/issues/69)
* **examples:** check the order id in the order-support example ([4c666eb](https://github.com/AliNaveed01/agentgauge/commit/4c666ebf6baa35b1f3ec2f9d8d736c32c0f6dd07)), closes [#74](https://github.com/AliNaveed01/agentgauge/issues/74)
* **scorers:** let trajectory_match check only the listed arguments ([9180f2c](https://github.com/AliNaveed01/agentgauge/commit/9180f2c6bb9c493419e9c902ebaaeaa6a5d59a81)), closes [#74](https://github.com/AliNaveed01/agentgauge/issues/74)
* **scripts:** draw the terminal demo GIF from real command output ([bdcb557](https://github.com/AliNaveed01/agentgauge/commit/bdcb557bd52ba59d34df22d09fb4a86eadf1e870)), closes [#70](https://github.com/AliNaveed01/agentgauge/issues/70)
* **scripts:** parse terminal colour output for the demo GIF ([4798809](https://github.com/AliNaveed01/agentgauge/commit/4798809ac8460ec122769a7c365cf1ab3010c075)), closes [#70](https://github.com/AliNaveed01/agentgauge/issues/70)


### Documentation

* add ADR 0020 on matching a subset of tool arguments ([6d8e737](https://github.com/AliNaveed01/agentgauge/commit/6d8e737caf0717cb72228667c7727d63ecc57248)), closes [#74](https://github.com/AliNaveed01/agentgauge/issues/74)
* add the terminal demo GIF ([5835836](https://github.com/AliNaveed01/agentgauge/commit/58358369b552313ea44c53408b0c6397e1b40165)), closes [#70](https://github.com/AliNaveed01/agentgauge/issues/70)
* add the worked example of swapping a model, with the real results ([1964d79](https://github.com/AliNaveed01/agentgauge/commit/1964d792c8db176f9f55ac65e2590f087677452c)), closes [#69](https://github.com/AliNaveed01/agentgauge/issues/69)
* describe trajectory_match with a list of arguments ([7125ffb](https://github.com/AliNaveed01/agentgauge/commit/7125ffb6a8f8013e3653d065a6b4881ba983ffad)), closes [#74](https://github.com/AliNaveed01/agentgauge/issues/74)
* drop the demo GIF from the not-built list ([1d2c966](https://github.com/AliNaveed01/agentgauge/commit/1d2c9661dedb852ed59fa1652c68ffdfba04199e)), closes [#70](https://github.com/AliNaveed01/agentgauge/issues/70)
* **examples:** add the HTML report of the two real runs ([302aae7](https://github.com/AliNaveed01/agentgauge/commit/302aae7aaa63f633c5a9dab56310937003efa29d)), closes [#69](https://github.com/AliNaveed01/agentgauge/issues/69)
* link the worked example from the README and the landing page ([9bceb59](https://github.com/AliNaveed01/agentgauge/commit/9bceb59b933bc44de89bc867379641834e253110)), closes [#69](https://github.com/AliNaveed01/agentgauge/issues/69)
* re-measure the worked example with the order id checked ([0cec72c](https://github.com/AliNaveed01/agentgauge/commit/0cec72c7efe752d8073de4a0867159cca07dbd35)), closes [#74](https://github.com/AliNaveed01/agentgauge/issues/74)
* regenerate the real-agent report from the new runs ([5f08069](https://github.com/AliNaveed01/agentgauge/commit/5f08069bb31c646bb09a9b9730dcec65c01f374b)), closes [#74](https://github.com/AliNaveed01/agentgauge/issues/74)
* show the demo GIF in the README and on the landing page ([cebb3c5](https://github.com/AliNaveed01/agentgauge/commit/cebb3c5f7b63bb60214883dca6c7d974960989a0)), closes [#70](https://github.com/AliNaveed01/agentgauge/issues/70)

## [0.4.0](https://github.com/AliNaveed01/agentgauge/compare/v0.3.0...v0.4.0) (2026-11-17)


### Features

* **core:** keep a case's input on its result ([4bfa502](https://github.com/AliNaveed01/agentgauge/commit/4bfa502655b1dfc7314f340ca9463a35f6c5b404)), closes [#57](https://github.com/AliNaveed01/agentgauge/issues/57)
* **report:** show each case's input in the case detail ([7b9a8de](https://github.com/AliNaveed01/agentgauge/commit/7b9a8de9255eae57c12804a92ed001d42992cc1b)), closes [#57](https://github.com/AliNaveed01/agentgauge/issues/57)
* **runner:** record each case's input in its result ([27d1ca9](https://github.com/AliNaveed01/agentgauge/commit/27d1ca94393eebe2c633646a2344e6053de7099a)), closes [#57](https://github.com/AliNaveed01/agentgauge/issues/57)
* **storage:** persist case inputs in schema migration 3 ([dfa4efc](https://github.com/AliNaveed01/agentgauge/commit/dfa4efc458e51dcd61613680657c5b2eb5ea8066)), closes [#57](https://github.com/AliNaveed01/agentgauge/issues/57)


### Bug Fixes

* **cli:** name compare's arguments BASELINE and CANDIDATE in the help ([badaacd](https://github.com/AliNaveed01/agentgauge/commit/badaacd366a99251040ae4966e92485e109cf285)), closes [#64](https://github.com/AliNaveed01/agentgauge/issues/64)


### Documentation

* add the command reference, tested against the CLI ([5c4ece5](https://github.com/AliNaveed01/agentgauge/commit/5c4ece59abd537ed48914478fcbafb135a9fde82)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)
* add the mkdocs site skeleton and landing page ([83c1661](https://github.com/AliNaveed01/agentgauge/commit/83c1661b8cda944b09d2c4198745cb36e0706abe)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)
* add the quickstart page ([bb1f3d7](https://github.com/AliNaveed01/agentgauge/commit/bb1f3d774a0330507bd588b0fa9cea876cd280d5)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)
* add the writing-a-suite page with the scorer table ([9ceeb3f](https://github.com/AliNaveed01/agentgauge/commit/9ceeb3feba98f694ec9b7abcd19e4375e48d2ee3)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)
* link repository files by URL so the site builds strictly ([790ae4d](https://github.com/AliNaveed01/agentgauge/commit/790ae4d5460c3c39a71e1a8167cf7e748a1e16dc)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)
* list the decision records on the site, generated from the files ([18cc37e](https://github.com/AliNaveed01/agentgauge/commit/18cc37e6d500aac579ae54b67287e2ac5329f3e6)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)
* pin the example workflow to the v0.3.0 tag and say the action runs in CI ([dd2a559](https://github.com/AliNaveed01/agentgauge/commit/dd2a55926e9cca3f4d0c2ebbe05ea12972827b09)), closes [#64](https://github.com/AliNaveed01/agentgauge/issues/64)
* point the README at the docs ([14c51f8](https://github.com/AliNaveed01/agentgauge/commit/14c51f8a69b53c727ebba16945d3b2a2274a60a8)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)
* put the guides and the benchmark in the site navigation ([0289202](https://github.com/AliNaveed01/agentgauge/commit/028920292cccc524622c108a7a0e6e9969ae6722)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)
* record case inputs (ADR 0019) and refresh the example report ([b521d24](https://github.com/AliNaveed01/agentgauge/commit/b521d242607b6d6d2c604886596b2f3305b181cf)), closes [#57](https://github.com/AliNaveed01/agentgauge/issues/57)
* say how to build and extend the docs site ([ee824cf](https://github.com/AliNaveed01/agentgauge/commit/ee824cfb896766f9ae01f05c43242ef7c8fb24f6)), closes [#66](https://github.com/AliNaveed01/agentgauge/issues/66)

## [0.3.0](https://github.com/AliNaveed01/agentgauge/compare/v0.2.0...v0.3.0) (2026-11-12)


### Features

* **action:** add a GitHub Action that fails only on a significant regression ([bcbffae](https://github.com/AliNaveed01/agentgauge/commit/bcbffaea0684da1c4e034a4c2e744d9eb54cbaf0)), closes [#52](https://github.com/AliNaveed01/agentgauge/issues/52)
* **benchmarks:** add a multi-step tool-loop suite and a thinking switch ([b290abc](https://github.com/AliNaveed01/agentgauge/commit/b290abca5cf590db01ac697275c7154f25d6d78b)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* **cli:** add --baseline to report to include a comparison ([25eefcc](https://github.com/AliNaveed01/agentgauge/commit/25eefccf083b2924dae04e18ba493b1ed79c454b)), closes [#60](https://github.com/AliNaveed01/agentgauge/issues/60)
* **cli:** add agentgauge compare with latest and previous selection ([077c14d](https://github.com/AliNaveed01/agentgauge/commit/077c14d4c77ca95966597fc27e0d98275951e226)), closes [#50](https://github.com/AliNaveed01/agentgauge/issues/50)
* **cli:** add agentgauge report to write a run as HTML ([e497def](https://github.com/AliNaveed01/agentgauge/commit/e497def80741707fe0dad65034a18f4b8f8550c6)), closes [#58](https://github.com/AliNaveed01/agentgauge/issues/58)
* **cli:** add calibrate --fail-under ([a85a231](https://github.com/AliNaveed01/agentgauge/commit/a85a23179b6c7a9df0e11075a7f2acb40f088a37)), closes [#42](https://github.com/AliNaveed01/agentgauge/issues/42)
* **cli:** add import-otel command ([468f619](https://github.com/AliNaveed01/agentgauge/commit/468f61904be892e6fb040925606b5fbfa3f96f5d)), closes [#41](https://github.com/AliNaveed01/agentgauge/issues/41)
* **cli:** add runs show --trajectory ([7611e04](https://github.com/AliNaveed01/agentgauge/commit/7611e0406a322ad36860d9d6bf7f7592a6b57bd7)), closes [#40](https://github.com/AliNaveed01/agentgauge/issues/40)
* **compare:** add the exact McNemar test and a paired bootstrap interval ([c1ca443](https://github.com/AliNaveed01/agentgauge/commit/c1ca443d22179d0239ceeb6fbdcab9378135533a)), closes [#48](https://github.com/AliNaveed01/agentgauge/issues/48)
* **compare:** compare two runs and decide on a regression ([d1d3e85](https://github.com/AliNaveed01/agentgauge/commit/d1d3e8578778cb08db0b17fee2d66f761c79b742)), closes [#49](https://github.com/AliNaveed01/agentgauge/issues/49)
* **compare:** pair two runs by case id ([a1bc657](https://github.com/AliNaveed01/agentgauge/commit/a1bc6576a7ce520401429e374048833b86fead95)), closes [#47](https://github.com/AliNaveed01/agentgauge/issues/47)
* **compare:** render a comparison as markdown or JSON ([ae129a7](https://github.com/AliNaveed01/agentgauge/commit/ae129a70a4756be94bd6e6cd7d001999643324c8)), closes [#51](https://github.com/AliNaveed01/agentgauge/issues/51)
* **core:** add trajectory, agent config and tool mock models ([9288275](https://github.com/AliNaveed01/agentgauge/commit/92882751fc418ec09fa3920e894361d0073b7b6e)), closes [#36](https://github.com/AliNaveed01/agentgauge/issues/36)
* **core:** resolve relative rubric paths against the suite file ([bf45722](https://github.com/AliNaveed01/agentgauge/commit/bf45722d32710aa76e68f6d096cec4e9a807bfe7)), closes [#42](https://github.com/AliNaveed01/agentgauge/issues/42)
* **otel:** import OTLP GenAI traces as scorable trajectories ([528a4c9](https://github.com/AliNaveed01/agentgauge/commit/528a4c9502585bb9d18a7297ebe67614fb87e248)), closes [#41](https://github.com/AliNaveed01/agentgauge/issues/41)
* **providers:** script multi-step fake responses with tool calls ([017e10d](https://github.com/AliNaveed01/agentgauge/commit/017e10ddb3ca41195634c1c374128eb736f89b15)), closes [#37](https://github.com/AliNaveed01/agentgauge/issues/37)
* **providers:** send extra request-body fields to OpenAI-compatible servers ([217f5c1](https://github.com/AliNaveed01/agentgauge/commit/217f5c129f3fc0bbf6d4f4b4cf27879f0b80e76f)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* **report:** add a self-contained page with light and dark themes ([bd46812](https://github.com/AliNaveed01/agentgauge/commit/bd4681290b9548249067852036a75c0d8762f730)), closes [#55](https://github.com/AliNaveed01/agentgauge/issues/55)
* **report:** add the comparison section ([d97b018](https://github.com/AliNaveed01/agentgauge/commit/d97b018a60b15dd142a1bafb0da412824da00a5c)), closes [#59](https://github.com/AliNaveed01/agentgauge/issues/59)
* **report:** draw the pass-rate change as an inline SVG ([0878ee3](https://github.com/AliNaveed01/agentgauge/commit/0878ee3ecd9f1d092dcd1977da1de890067d1d99)), closes [#59](https://github.com/AliNaveed01/agentgauge/issues/59)
* **report:** escape every dynamic value in one place ([f585ae6](https://github.com/AliNaveed01/agentgauge/commit/f585ae6a2a67473ae419160895194580c720f844)), closes [#55](https://github.com/AliNaveed01/agentgauge/issues/55)
* **report:** list the cases with status, scores and the reason for a failure ([69884be](https://github.com/AliNaveed01/agentgauge/commit/69884be676f788cf62b77bf2ae174ba5304698f8)), closes [#56](https://github.com/AliNaveed01/agentgauge/issues/56)
* **report:** show each case's output, tool calls, scores and error ([e069e10](https://github.com/AliNaveed01/agentgauge/commit/e069e1067f6caa680e58b3f9028c315a54312ab2)), closes [#57](https://github.com/AliNaveed01/agentgauge/issues/57)
* **report:** show the agent trajectory in the case detail ([e130644](https://github.com/AliNaveed01/agentgauge/commit/e130644a353d363005f318b47549e37515b40418)), closes [#57](https://github.com/AliNaveed01/agentgauge/issues/57)
* **report:** summarise a run ([b2f64a4](https://github.com/AliNaveed01/agentgauge/commit/b2f64a407413bbac16742a9190a64e0b148f2fe9)), closes [#56](https://github.com/AliNaveed01/agentgauge/issues/56)
* **runner:** run cases as a multi-step tool-loop agent ([901a70e](https://github.com/AliNaveed01/agentgauge/commit/901a70eaa2919fb139abe1532e6eb40228989d2a)), closes [#37](https://github.com/AliNaveed01/agentgauge/issues/37)
* **scorers:** add trajectory_match and trajectory_budget scorers ([111a75b](https://github.com/AliNaveed01/agentgauge/commit/111a75b7b876010bb3ac41561b79ee9748b2512b)), closes [#38](https://github.com/AliNaveed01/agentgauge/issues/38)
* **scripts:** draw the kappa-by-model chart from benchmark results ([03aa2a4](https://github.com/AliNaveed01/agentgauge/commit/03aa2a4058639e1dee25cb924bc0584fd854c1d1)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* **scripts:** mark runs with no valid verdicts on the kappa chart ([b9f183e](https://github.com/AliNaveed01/agentgauge/commit/b9f183e3251d179c499119c359f5131a96947ee2)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* **storage:** persist trajectories in schema migration 2 ([740dda2](https://github.com/AliNaveed01/agentgauge/commit/740dda2b7bd7e2aba02a5b8e17ddd99709883320)), closes [#39](https://github.com/AliNaveed01/agentgauge/issues/39)


### Bug Fixes

* **compare:** never print a negative zero latency change ([59355a4](https://github.com/AliNaveed01/agentgauge/commit/59355a4e13a3c25a15e8922e6047ce2c08f9149e)), closes [#51](https://github.com/AliNaveed01/agentgauge/issues/51)
* **otel:** take the final answer from the latest chat span that has one ([187594c](https://github.com/AliNaveed01/agentgauge/commit/187594c14892d2d851f33b0a98b0ebc031fad86e)), closes [#41](https://github.com/AliNaveed01/agentgauge/issues/41)
* **report:** style links with the theme and hide a zero cost ([440e3ae](https://github.com/AliNaveed01/agentgauge/commit/440e3ae4c10da6a0ea4771edebcb24844dcb4038)), closes [#56](https://github.com/AliNaveed01/agentgauge/issues/56)


### Documentation

* add the report guide, README section and an example report ([96b58ea](https://github.com/AliNaveed01/agentgauge/commit/96b58ea8c5f7f6a6c49e7ce3af18a03104f9e420)), closes [#61](https://github.com/AliNaveed01/agentgauge/issues/61)
* **adr:** record OTel import and M2 carryover decisions ([c77b3b2](https://github.com/AliNaveed01/agentgauge/commit/c77b3b20b674045abd47e11b61b30eb372cebf3c)), closes [#41](https://github.com/AliNaveed01/agentgauge/issues/41)
* **adr:** record the extended benchmark decisions ([b29ea24](https://github.com/AliNaveed01/agentgauge/commit/b29ea24771ee646edb343b30903c0f43aa0daf14)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* **adr:** record the HTML report decisions ([1f7a5af](https://github.com/AliNaveed01/agentgauge/commit/1f7a5af32e2cd00351848d1e1720e34c766ab2db)), closes [#61](https://github.com/AliNaveed01/agentgauge/issues/61)
* **adr:** record the regression comparison decisions ([d3d8f82](https://github.com/AliNaveed01/agentgauge/commit/d3d8f8271c6d613ea1319c93a9ec32f741283fca)), closes [#53](https://github.com/AliNaveed01/agentgauge/issues/53)
* **adr:** record trajectory and agent loop decisions ([8d250af](https://github.com/AliNaveed01/agentgauge/commit/8d250afcf59d055d6cf9bcc40d8cc2ae9c81f241)), closes [#36](https://github.com/AliNaveed01/agentgauge/issues/36)
* **benchmarks:** add qwen3:0.6b results with thinking on and off ([f32b6a8](https://github.com/AliNaveed01/agentgauge/commit/f32b6a87887a054ac63f7baaba55e7b8ef1f1bb5)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* **benchmarks:** add qwen3:4b results with thinking on and off ([1117e3b](https://github.com/AliNaveed01/agentgauge/commit/1117e3b45a912a15ae82a898efa9334e1b94f864)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* **benchmarks:** add the kappa-by-model chart ([24e1a42](https://github.com/AliNaveed01/agentgauge/commit/24e1a42cc21ffa0d2b9119d0f429bea67288edfc)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* **benchmarks:** report the ablation, the 4b run and the loop results ([e3cb7c8](https://github.com/AliNaveed01/agentgauge/commit/e3cb7c88cb429ccdf402475e7a791f0fc50f92c1)), closes [#45](https://github.com/AliNaveed01/agentgauge/issues/45)
* document trajectories, agent runs and OTel import ([6273528](https://github.com/AliNaveed01/agentgauge/commit/6273528c38731ed8722b5755ff09215292df0f66)), closes [#38](https://github.com/AliNaveed01/agentgauge/issues/38)
* **examples:** add a baseline and a regressed candidate for compare ([1894701](https://github.com/AliNaveed01/agentgauge/commit/1894701ef994dc4121847f3d14934617496d090d)), closes [#53](https://github.com/AliNaveed01/agentgauge/issues/53)
* **examples:** add multi-step agent and OTel import examples ([897e0be](https://github.com/AliNaveed01/agentgauge/commit/897e0be03fe49d7930e20b7bcfc1811ffa0bed62)), closes [#36](https://github.com/AliNaveed01/agentgauge/issues/36)
* explain regression comparison and the GitHub Action ([404043a](https://github.com/AliNaveed01/agentgauge/commit/404043a31354a50c1e28444998eb496d6b4ca745)), closes [#53](https://github.com/AliNaveed01/agentgauge/issues/53)

## [0.2.0](https://github.com/AliNaveed01/agentgauge/compare/v0.1.0...v0.2.0) (2026-11-05)


### Features

* **bench:** add tool-use and judge benchmark for OpenAI-compatible endpoints ([e0a65af](https://github.com/AliNaveed01/agentgauge/commit/e0a65af1f197cd68edf1e1f87cce46d6cb62db87)), closes [#34](https://github.com/AliNaveed01/agentgauge/issues/34)
* **calibration:** add accuracy, confusion matrix and per-class precision and recall ([3270754](https://github.com/AliNaveed01/agentgauge/commit/327075468da08462bcb894dee763ae9fa9441e28)), closes [#30](https://github.com/AliNaveed01/agentgauge/issues/30)
* **calibration:** add Cohen's kappa with quadratic weighting ([951ed7c](https://github.com/AliNaveed01/agentgauge/commit/951ed7c86ab2eda807dae1d49ef4ae6cab64a711)), closes [#30](https://github.com/AliNaveed01/agentgauge/issues/30)
* **calibration:** add label format and loader with file and line errors ([f982609](https://github.com/AliNaveed01/agentgauge/commit/f9826094db7d20c8a99471478cc91733b1158ad3)), closes [#29](https://github.com/AliNaveed01/agentgauge/issues/29)
* **calibration:** add seeded bootstrap kappa interval and calibrate report ([582adb0](https://github.com/AliNaveed01/agentgauge/commit/582adb0d48d2a95f38090039ecab53105c184da5)), closes [#30](https://github.com/AliNaveed01/agentgauge/issues/30)
* **cli:** add calibrate command ([1861d14](https://github.com/AliNaveed01/agentgauge/commit/1861d14ac9f4eff040c28c8d1d16a5e17bc0aced)), closes [#31](https://github.com/AliNaveed01/agentgauge/issues/31)
* **cli:** render calibration reports with a kappa trust warning ([2502a90](https://github.com/AliNaveed01/agentgauge/commit/2502a903469d63754ae0f6a731e47d8afeb8dc4d)), closes [#31](https://github.com/AliNaveed01/agentgauge/issues/31)
* **core:** add provenance details to Score ([ae6250c](https://github.com/AliNaveed01/agentgauge/commit/ae6250c9ec108eed428ce6ef512e6c1caf3d2cdc)), closes [#27](https://github.com/AliNaveed01/agentgauge/issues/27)
* **core:** offer suite tools to the model on every case ([477e388](https://github.com/AliNaveed01/agentgauge/commit/477e3889a227aaf98903911619b743c9213fca0b)), closes [#34](https://github.com/AliNaveed01/agentgauge/issues/34)
* **judge:** add Rubric and Scale models ([7cdba9b](https://github.com/AliNaveed01/agentgauge/commit/7cdba9b6a96783bf6f21ee8e1aad389b94e05143)), closes [#26](https://github.com/AliNaveed01/agentgauge/issues/26)
* **judge:** add SQLite judge cache keyed by the full judge input ([e4c9918](https://github.com/AliNaveed01/agentgauge/commit/e4c991819847dcb916abfeccbf276652b2675d86)), closes [#28](https://github.com/AliNaveed01/agentgauge/issues/28)
* **judge:** add versioned prompt template and rendering ([b0c13bc](https://github.com/AliNaveed01/agentgauge/commit/b0c13bc2e65ff17a9c7ef485123caf17223ba5e8)), closes [#26](https://github.com/AliNaveed01/agentgauge/issues/26)
* **judge:** load rubrics from YAML with file and line errors ([00ba027](https://github.com/AliNaveed01/agentgauge/commit/00ba0277bcf657b93d974d2f4ff84c2d19ee3f7a)), closes [#26](https://github.com/AliNaveed01/agentgauge/issues/26)
* **judge:** parse and validate judge verdicts ([36df2dd](https://github.com/AliNaveed01/agentgauge/commit/36df2dd9fdfe9cfe2781f26d1ab50e4376adb6cb)), closes [#27](https://github.com/AliNaveed01/agentgauge/issues/27)
* **providers:** let the fake provider match responses by substring ([8ec5142](https://github.com/AliNaveed01/agentgauge/commit/8ec514292c3614a82bfbde52ffb8c503f14ae8a3)), closes [#32](https://github.com/AliNaveed01/agentgauge/issues/32)
* **runner:** close scorers that hold resources when a run ends ([d3b293f](https://github.com/AliNaveed01/agentgauge/commit/d3b293f34f692064687fe62fa77c49e8c4bddce0)), closes [#27](https://github.com/AliNaveed01/agentgauge/issues/27)
* **scorers:** add llm_judge scorer with one retry and provenance ([e812a77](https://github.com/AliNaveed01/agentgauge/commit/e812a77fd6f9f2dc9dffbfa130455ad47b69517f)), closes [#27](https://github.com/AliNaveed01/agentgauge/issues/27)
* **scorers:** add tool_call scorer ([c5adbeb](https://github.com/AliNaveed01/agentgauge/commit/c5adbeb8bdbbacac7960b455e8fbabd8f807fefe)), closes [#34](https://github.com/AliNaveed01/agentgauge/issues/34)
* **scorers:** serve llm_judge replies from the judge cache ([3c5f7b4](https://github.com/AliNaveed01/agentgauge/commit/3c5f7b4cdeb1c42997ac07469222d2c3a43cbc27)), closes [#28](https://github.com/AliNaveed01/agentgauge/issues/28)


### Bug Fixes

* **cli:** keep the confusion matrix title on one line ([8ba7a2f](https://github.com/AliNaveed01/agentgauge/commit/8ba7a2feb5a9ffe1a9736fca7bb7978e87e95c06)), closes [#31](https://github.com/AliNaveed01/agentgauge/issues/31)


### Documentation

* **adr:** record calibrate command decisions ([f71826a](https://github.com/AliNaveed01/agentgauge/commit/f71826a871a34655afd51e18943af919aeac6ff6)), closes [#31](https://github.com/AliNaveed01/agentgauge/issues/31)
* **adr:** record judge cache decisions ([a0ce978](https://github.com/AliNaveed01/agentgauge/commit/a0ce978e99396cf10119bd2c1161bd1ca493f5f1)), closes [#28](https://github.com/AliNaveed01/agentgauge/issues/28)
* **adr:** record label and calibration metric decisions ([8208ce7](https://github.com/AliNaveed01/agentgauge/commit/8208ce701f822051a757ebab72a852b7e38e0108)), closes [#30](https://github.com/AliNaveed01/agentgauge/issues/30)
* **adr:** record llm_judge scorer decisions ([ea6c883](https://github.com/AliNaveed01/agentgauge/commit/ea6c883cc23f6a34339942bb3d727a50759bd465)), closes [#27](https://github.com/AliNaveed01/agentgauge/issues/27)
* **adr:** record rubric and prompt template decisions ([a216a17](https://github.com/AliNaveed01/agentgauge/commit/a216a177473723bdeba4776728fe963cd40ecdc4)), closes [#26](https://github.com/AliNaveed01/agentgauge/issues/26)
* **adr:** record tool-use benchmark decisions ([90f4c9e](https://github.com/AliNaveed01/agentgauge/commit/90f4c9e98a4e3261bc49dd249ec23ce460371f0b)), closes [#34](https://github.com/AliNaveed01/agentgauge/issues/34)
* **bench:** add qwen3:0.6b results on local Ollama ([86e72d8](https://github.com/AliNaveed01/agentgauge/commit/86e72d8740d127f05556d21d7d688d2532caa341)), closes [#34](https://github.com/AliNaveed01/agentgauge/issues/34)
* document installing from PyPI ([dcc31b0](https://github.com/AliNaveed01/agentgauge/commit/dcc31b067cbc1337f8b50439323154a0de9b1e4d))
* **examples:** add a judge calibration example ([53a05a6](https://github.com/AliNaveed01/agentgauge/commit/53a05a6bc34c0bd1a55d63efc099be8734c20e22)), closes [#32](https://github.com/AliNaveed01/agentgauge/issues/32)
* explain judge calibration ([bc485c5](https://github.com/AliNaveed01/agentgauge/commit/bc485c58c007bbdb6a73398f4e6d2f46345ab005)), closes [#32](https://github.com/AliNaveed01/agentgauge/issues/32)
* mention the llm_judge scorer and calibrate in the README ([795178c](https://github.com/AliNaveed01/agentgauge/commit/795178cbd20c67e24c8392dcfe92d0d78d2f2192)), closes [#32](https://github.com/AliNaveed01/agentgauge/issues/32)

## [0.1.0](https://github.com/AliNaveed01/agentgauge/compare/v0.0.1...v0.1.0) (2026-11-04)


### Features

* **cli:** add run command ([#10](https://github.com/AliNaveed01/agentgauge/issues/10)) ([b82b0a3](https://github.com/AliNaveed01/agentgauge/commit/b82b0a30d66f4d88368901fb0da35b59161039d7))
* **cli:** add runs list command ([#10](https://github.com/AliNaveed01/agentgauge/issues/10)) ([9b77fc2](https://github.com/AliNaveed01/agentgauge/commit/9b77fc2a1a044c688241bac93fe535af4a3c02cb))
* **cli:** add runs show command ([#10](https://github.com/AliNaveed01/agentgauge/issues/10)) ([7619801](https://github.com/AliNaveed01/agentgauge/commit/76198017ae97e894f96e66f3dd08b1059aa3ba89))
* **cli:** add typer app and agentgauge entry point ([#10](https://github.com/AliNaveed01/agentgauge/issues/10)) ([cd1b4bc](https://github.com/AliNaveed01/agentgauge/commit/cd1b4bc616024b8296e3b3e9b8a85c2f85d5cb9d))
* **cli:** render runs and run lists as Rich tables ([#10](https://github.com/AliNaveed01/agentgauge/issues/10)) ([e20030d](https://github.com/AliNaveed01/agentgauge/commit/e20030d544416cff369c0904fec782c1d8170fa6))
* **core:** add CaseResult.passed ([#8](https://github.com/AliNaveed01/agentgauge/issues/8)) ([8ef4ce7](https://github.com/AliNaveed01/agentgauge/commit/8ef4ce73d958323bf5bb0f3dc00f36b96132ec98))
* **core:** add chat request, tool and params models ([60827aa](https://github.com/AliNaveed01/agentgauge/commit/60827aa48c84adc8d64180758fe82815b03603bf))
* **core:** add frozen domain models ([5c3fb2b](https://github.com/AliNaveed01/agentgauge/commit/5c3fb2b1f5be55e2fb6ed8b7052c286e50ad3520))
* **core:** add optional provider config to Suite ([#10](https://github.com/AliNaveed01/agentgauge/issues/10)) ([47c0463](https://github.com/AliNaveed01/agentgauge/commit/47c0463f8657e690f2d827ea06d035a5a127adbd))
* **core:** add ScorerSpec and accept it in Suite scorers ([#6](https://github.com/AliNaveed01/agentgauge/issues/6)) ([897f7e8](https://github.com/AliNaveed01/agentgauge/commit/897f7e87b413cda7a7b66d2b6b1261f10550a6d7))
* **core:** add tool_calls to Message with role validation ([93a62a7](https://github.com/AliNaveed01/agentgauge/commit/93a62a7cd9f90046f03ebf78b2bdd5310a88dba8))
* **core:** add YAML and JSONL suite loader ([73bac6e](https://github.com/AliNaveed01/agentgauge/commit/73bac6eb5d77d11e72ca39dad33103b8068e6888))
* **core:** record latency and cost on CaseResult ([#8](https://github.com/AliNaveed01/agentgauge/issues/8)) ([3fccd33](https://github.com/AliNaveed01/agentgauge/commit/3fccd3345b10795372fb004b0b8485d0870d3f4a))
* **providers:** add deterministic FakeProvider ([771e00b](https://github.com/AliNaveed01/agentgauge/commit/771e00b40a10d1801ab4c799c04dd4b1e3efe3ff))
* **providers:** add OpenAI-compatible adapter ([6a665a3](https://github.com/AliNaveed01/agentgauge/commit/6a665a399132fab5f33e21463e494380402d3a28))
* **providers:** add Provider protocol ([b001189](https://github.com/AliNaveed01/agentgauge/commit/b001189c800fece73b3e20bebbb97b7a1c880c85))
* **providers:** add ProviderError ([5222745](https://github.com/AliNaveed01/agentgauge/commit/5222745622b82af73d881ad0b382086b89c63e5a))
* **providers:** build providers from config ([#10](https://github.com/AliNaveed01/agentgauge/issues/10)) ([4e03a3b](https://github.com/AliNaveed01/agentgauge/commit/4e03a3b0b6d5e18df2925da05416a1121d3a3caf))
* **providers:** count tool calls in fake prompt tokens ([e33ac6c](https://github.com/AliNaveed01/agentgauge/commit/e33ac6c1b3558619f083ec47829d6cf6ac1ef808))
* **runner:** add run_suite to execute and score a suite ([#8](https://github.com/AliNaveed01/agentgauge/issues/8)) ([bbfeeb9](https://github.com/AliNaveed01/agentgauge/commit/bbfeeb9356c72e5fec9e6b773f871a283cbc389f))
* **runner:** bound in-flight cases with a concurrency limit ([#8](https://github.com/AliNaveed01/agentgauge/issues/8)) ([0df1200](https://github.com/AliNaveed01/agentgauge/commit/0df12005ea95a582ea186e29907de88941abcac2))
* **runner:** record case failures without aborting the run ([#8](https://github.com/AliNaveed01/agentgauge/issues/8)) ([5a617b1](https://github.com/AliNaveed01/agentgauge/commit/5a617b1dd2ec9b3d4d11513e0d33b4c9a8f9ee20))
* **scorers:** add contains scorer ([#7](https://github.com/AliNaveed01/agentgauge/issues/7)) ([0a28614](https://github.com/AliNaveed01/agentgauge/commit/0a286148e9f913875dd589cdd921c9e2f85c5baf))
* **scorers:** add exact_match scorer ([#7](https://github.com/AliNaveed01/agentgauge/issues/7)) ([8c3ffac](https://github.com/AliNaveed01/agentgauge/commit/8c3ffac9ca29d7b84006d484bbe2df4a4b70e6bf))
* **scorers:** add JSON Schema subset validator ([#7](https://github.com/AliNaveed01/agentgauge/issues/7)) ([21bfa95](https://github.com/AliNaveed01/agentgauge/commit/21bfa957ef4dfb847fcb0b50549405215db081f9))
* **scorers:** add json_schema scorer ([#7](https://github.com/AliNaveed01/agentgauge/issues/7)) ([f2f0be8](https://github.com/AliNaveed01/agentgauge/commit/f2f0be8f8f4dca1697a89dd27e9159b8cdb07257))
* **scorers:** add name-based scorer registry ([#6](https://github.com/AliNaveed01/agentgauge/issues/6)) ([3941775](https://github.com/AliNaveed01/agentgauge/commit/3941775186524841b962b03b890c40bee500e626))
* **scorers:** add numeric_tolerance scorer ([#7](https://github.com/AliNaveed01/agentgauge/issues/7)) ([6614c29](https://github.com/AliNaveed01/agentgauge/commit/6614c293c96c001d39d051b02bcdc0d79bd9c006))
* **scorers:** add regex scorer ([#7](https://github.com/AliNaveed01/agentgauge/issues/7)) ([de5ffde](https://github.com/AliNaveed01/agentgauge/commit/de5ffde0a0207a8930ff1a842de219bd9374ae0c))
* **scorers:** add Scorer protocol ([#6](https://github.com/AliNaveed01/agentgauge/issues/6)) ([9c56bb2](https://github.com/AliNaveed01/agentgauge/commit/9c56bb2fa4f9e51e53ec739d48810e54ac19e7f0))
* **storage:** add get_run with unique id prefix lookup ([#9](https://github.com/AliNaveed01/agentgauge/issues/9)) ([305b0b6](https://github.com/AliNaveed01/agentgauge/commit/305b0b674b18d098fc17d290ec6e323f501f242d))
* **storage:** add initial runs and case_results schema ([#9](https://github.com/AliNaveed01/agentgauge/issues/9)) ([541797d](https://github.com/AliNaveed01/agentgauge/commit/541797dc2c0d3af1c047ff3ebe9f849dc2eb4bfb))
* **storage:** add list_runs with outcome summaries ([#9](https://github.com/AliNaveed01/agentgauge/issues/9)) ([49f5317](https://github.com/AliNaveed01/agentgauge/commit/49f53177a7ad679bd9a75b5b6273a8ea6320a901))
* **storage:** add RunStore with save_run ([#9](https://github.com/AliNaveed01/agentgauge/issues/9)) ([62eaae6](https://github.com/AliNaveed01/agentgauge/commit/62eaae61e3417e9c8713a13f1b9ba993616c248b))
* **storage:** add schema migration runner ([#9](https://github.com/AliNaveed01/agentgauge/issues/9)) ([353d8f8](https://github.com/AliNaveed01/agentgauge/commit/353d8f869eb7df665ed1e82df51acf4ec77d935b))


### Bug Fixes

* **storage:** close the connection when opening the store fails ([#9](https://github.com/AliNaveed01/agentgauge/issues/9)) ([18cd2f5](https://github.com/AliNaveed01/agentgauge/commit/18cd2f5e2f52d89bce205be28126ba6b8dcbb525))


### Documentation

* add ADR 0001 on recording decisions ([31c6c51](https://github.com/AliNaveed01/agentgauge/commit/31c6c51ebc6525a91aecd5c06e82cd096ee3ace8))
* add ADR 0002 on the provider interface ([d8a990c](https://github.com/AliNaveed01/agentgauge/commit/d8a990c0dc2304c8ed306e33f3124ae5190ef1bb))
* add ADR 0003 on scorer interface and registry ([#6](https://github.com/AliNaveed01/agentgauge/issues/6)) ([7d21894](https://github.com/AliNaveed01/agentgauge/commit/7d21894c3f55bf22e22be4daa6a4e5a33306680f))
* add ADR 0004 on deterministic scorer semantics ([#7](https://github.com/AliNaveed01/agentgauge/issues/7)) ([9448f8b](https://github.com/AliNaveed01/agentgauge/commit/9448f8bb3d3084cb0157cecbfcb29eb4325c6bd9))
* add ADR 0005 on runner semantics ([#8](https://github.com/AliNaveed01/agentgauge/issues/8)) ([60eaad7](https://github.com/AliNaveed01/agentgauge/commit/60eaad7b2ebef9a4337ac5ec269b5879147292c0))
* add ADR 0006 on run storage ([#9](https://github.com/AliNaveed01/agentgauge/issues/9)) ([c9a07dd](https://github.com/AliNaveed01/agentgauge/commit/c9a07dd8427bdd5fc469737b0c1ae2551ac420cf))
* add ADR 0007 on CLI behaviour and suite provider config ([#10](https://github.com/AliNaveed01/agentgauge/issues/10)) ([43755e8](https://github.com/AliNaveed01/agentgauge/commit/43755e800fad1ffde7594db398bd9ea33bb5e135))
* add code of conduct ([7e9a57d](https://github.com/AliNaveed01/agentgauge/commit/7e9a57d4ec67eb99215abc958426167248226c12))
* add contributing guide ([cf2fdf0](https://github.com/AliNaveed01/agentgauge/commit/cf2fdf014b67c24973172ad258a8e607692600ce))
* add issue and pull request templates ([d88521a](https://github.com/AliNaveed01/agentgauge/commit/d88521a99e12634db03753ee3f0a46aa20afb888))
* add security policy ([3f8e1d9](https://github.com/AliNaveed01/agentgauge/commit/3f8e1d9003988b3c476abcfead2e0d423e5842a9))
* **examples:** add basic example suite on the fake provider ([#11](https://github.com/AliNaveed01/agentgauge/issues/11)) ([7d3ddf3](https://github.com/AliNaveed01/agentgauge/commit/7d3ddf323c44bb8e143e6fe14173482d21b70ced))
* update ADR 0002 for tool-call messages ([7044009](https://github.com/AliNaveed01/agentgauge/commit/704400928cebaf82e1cba3214b5cc12ab4c2818a))
* write README quickstart and suite guide ([#11](https://github.com/AliNaveed01/agentgauge/issues/11)) ([9e12c2f](https://github.com/AliNaveed01/agentgauge/commit/9e12c2fbd77065391accd62570d2c18d3e6eab94))
