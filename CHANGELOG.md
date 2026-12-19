# CHANGELOG


## v4.40.2-rc.1 (2026-12-19)

### Bug Fixes

- Update health check configuration and add health page test
  ([#3905](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3905),
  [`6a3ecd0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6a3ecd017260c04ac4b69c3637f717567ebaff6d))


## v4.40.1 (2026-12-15)

### Bug Fixes

- Add auditing to bulk delete and single delete operations
  ([#3904](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3904),
  [`28daae1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/28daae10fcdfd139a38df885d994af662ba2bddc))


## v4.40.0 (2026-12-15)

### Bug Fixes

- Prevent duplicate articles when filtering by multiple launches
  ([#3899](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3899),
  [`91bd1db`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/91bd1db950808ba06eaabbea7538b73b06ba5d95))

### Chores

- **deps**: Bump astral-sh/setup-uv from 10.4.0 to 10.4.2 in the package-updates group
  ([#3901](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3901),
  [`4522f66`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/4522f661dffdb84b13d25db0b0878affcaaf95fc))

- **deps**: Bump the package-updates group with 2 updates
  ([#3903](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3903),
  [`1d684a7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1d684a7260d3c8b0e30458f63378b0bc6223926b))

- **deps**: Bump the package-updates group with 4 updates
  ([#3902](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3902),
  [`6764775`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/67647753c913ba9160e9b5619d1f8eb60c051610))

### Features

- Add admin enabled setting ([#3900](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3900),
  [`19b4982`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/19b498270292172d7b5adfd9834fdf6f83d49f49))


## v4.39.1 (2026-12-13)

### Bug Fixes

- Improve pagination handling in LL2 import process
  ([`e067d97`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e067d9720e75b3e0c4b72e36965840dad66fc6e0))

### Refactoring

- Consolidate item processing
  ([#3896](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3896),
  [`c4a696f`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c4a696f3127e0a91de3c61839182de256b8fd51c))

- Streamline filter classes and consolidate keyword handling
  ([#3897](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3897),
  [`ef80d51`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ef80d51bf6b3f993fcfddc620832e513dc377397))


## v4.39.0 (2026-12-13)

### Bug Fixes

- Add id tie-breaker to list ordering so pages don't repeat or skip items
  ([#3888](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3888),
  [`1d71ee3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1d71ee3c2f1501ca6b9abe79cdebd74f66f4bea8))

- Hide the internal audited flag from GraphQL
  ([#3894](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3894),
  [`d3efc74`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d3efc74a08cdca62e1cac2179c5c7f4d5bfdf1a1))

- Make report URLs unique so overlapping imports can't store a report twice
  ([#3889](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3889),
  [`d7cb2c0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d7cb2c0b0e281a5f2c8107c6cb1632d42a1c4cb0))

### Chores

- Drop direct feedparser, pyyaml and uritemplate dependencies
  ([#3895](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3895),
  [`9d39d28`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9d39d2869b66eb09c075f633de3476076d42d34a))

- Remove unused LL2 response types, ClientOptions and NewsSiteSerializer
  ([#3893](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3893),
  [`ce2bc80`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ce2bc80492e35c588077b27fe9d1dd46418e0507))

- **deps**: Bump django from 5.2.19 to 5.2.20
  ([#3892](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3892),
  [`bde544c`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/bde544c28d215c9bfa5950f887ff3a9630a407dc))


## v4.38.0 (2026-12-08)

### Bug Fixes

- Apply the REST API's offset limit and throttle to GraphQL
  ([#3886](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3886),
  [`5388b53`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5388b53e4c0fb8add291037502d3c79d33d23330))

- Don't cache authors in the news importer, a rolled back author broke later items
  ([#3885](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3885),
  [`a0d4e7a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a0d4e7a6f47aef104df147d2091c490b39b08871))

- No s3 ([#3873](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3873),
  [`e641f15`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e641f153ed65709883dd0a4284cc441ade3e5be1))

- Soft delete everything in the admin and hide deleted rows from the API
  ([#3884](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3884),
  [`bdd6bea`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/bdd6bea2f89efc04c8e70a12d2a4135384fd858c))

### Chores

- **deps**: Bump dnspython from 2.9.0 to 2.9.2
  ([#3877](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3877),
  [`094e61b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/094e61b903c205137d32b3742451ea39750131c6))

- **deps**: Bump soupsieve from 3.0.4 to 4.0
  ([#3876](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3876),
  [`c8fecdb`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c8fecdbdcac5073ac2e2a871d4816c99e0051f6b))

- **deps**: Bump the package-updates group across 1 directory with 12 updates
  ([#3883](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3883),
  [`14d2e41`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/14d2e41d0f3bf8166f6b357dfd98c9a6e47d89a5))

- **deps**: Bump the package-updates group across 1 directory with 3 updates
  ([#3882](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3882),
  [`4731ae8`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/4731ae86c13dd27a4149ad99740c067064219dba))

- **deps**: Bump the package-updates group across 1 directory with 3 updates
  ([#3880](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3880),
  [`f83d1c7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/f83d1c7149e9c4ff0199872c71ef0fccf3cbf729))

- **deps**: Bump the package-updates group with 2 updates
  ([#3872](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3872),
  [`d6c6386`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d6c63860f71cb413c4d03ec792dbc5f9e625e1ae))


## v4.37.1 (2026-10-28)

### Bug Fixes

- Make sure errors group correctly in Glitch
  ([#3869](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3869),
  [`0984817`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/09848178c548e89c5e133afef62b513d9ebcdd80))


## v4.37.0 (2026-10-27)

### Bug Fixes

- Long titles and urls ([#3868](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3868),
  [`0b15044`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/0b1504470fc3f63562dc5807bb4e483ca8c6d594))

### Chores

- **deps**: Bump the package-updates group with 2 updates
  ([#3867](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3867),
  [`ad61060`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ad6106054abbd5d9b545d48ec9174d12992f9515))


## v4.36.0 (2026-10-26)

### Bug Fixes

- Add logging config and disable server side cursor
  ([#3865](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3865),
  [`6d8a8ae`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6d8a8aeb7a3989a316aa3ac2e5a4c4d94673bc78))

### Chores

- Update harvester ([#3866](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3866),
  [`246e34e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/246e34ebc01e3c67dabbdd498938805f091b51ba))


## v4.35.1 (2026-10-26)

### Performance Improvements

- Add authors to prefetched queryset
  ([#3862](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3862),
  [`d459553`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d4595535eedf5d4bde40362c00a787eabae7be2e))

- Cap offset ([#3863](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3863),
  [`13f3910`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/13f3910b8e45f149db4a831467397025c5f84954))


## v4.35.0 (2026-10-25)

### Chores

- Add GraphQL depth limit ([#3861](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3861),
  [`4519214`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/451921454a456a83d548082e71edf67836db6b16))

- Update packages ([#3860](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3860),
  [`b22bb27`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b22bb27165ba9b0dce900ebfedb92d8b25846865))

- **deps**: Bump gitpython from 3.1.62 to 3.2.1
  ([#3858](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3858),
  [`55f975a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/55f975a79e15ac393d0f0839a9a77a52d0bcc443))

### Performance Improvements

- Importer indexes ([#3859](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3859),
  [`0e6ae02`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/0e6ae022b177ed7a18b91475613ce984d3f2fd1b))


## v4.34.1 (2026-10-24)

### Bug Fixes

- Handle list of items as of Django 5
  ([#3856](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3856),
  [`fd06e1a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/fd06e1a23d04b9fec882661fb9ae9084d906f624))


## v4.34.0 (2026-10-21)

### Chores

- **deps**: Bump certifi from 2026.7.22 to 2026.10.19
  ([#3850](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3850),
  [`8abbc37`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/8abbc3731c94033e3fc0935036fef0ef6087d4a1))

- **deps**: Bump gitpython from 3.1.58 to 3.1.62
  ([#3839](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3839),
  [`99547dd`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/99547dd1314897c99922f6ed9bc391238f507a20))

- **deps**: Bump sqlparse from 0.5.5 to 0.6.0
  ([#3826](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3826),
  [`fc3c1d2`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/fc3c1d2122dc403a194b8a46ace799ab9a80b4d0))

- **deps**: Bump the package-updates group across 1 directory with 2 updates
  ([#3847](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3847),
  [`df4fa38`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/df4fa38217d1eed16c0d2d687f4505762b102aec))

- **deps**: Bump the package-updates group across 1 directory with 3 updates
  ([#3849](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3849),
  [`850c6f6`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/850c6f6b90f663bda5f74b7a989cf756b487887c))

- **deps**: Bump the package-updates group across 1 directory with 3 updates
  ([#3846](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3846),
  [`2c2c5f2`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/2c2c5f27920a0102fa5b30cef82446869a11f706))

- **deps**: Bump the package-updates group across 1 directory with 3 updates
  ([#3831](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3831),
  [`5afaf5f`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5afaf5f280140277af43d474c2131975480bb28b))

- **deps**: Bump the package-updates group across 1 directory with 4 updates
  ([#3835](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3835),
  [`c66cbe1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c66cbe1fcb74b06009d50f3e1a47b7a8a196ff9a))

- **deps**: Bump the package-updates group across 1 directory with 7 updates
  ([#3830](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3830),
  [`97510fd`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/97510fdc70f04772d317a98d64f1e4d3de6e58d7))

- **deps**: Bump the package-updates group with 2 updates
  ([#3840](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3840),
  [`21af1b7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/21af1b7655a79c2dfde964b64427463327e04e4c))

- **deps**: Bump the package-updates group with 3 updates
  ([#3843](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3843),
  [`c6d0cde`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c6d0cdec3c35f6642dcca9d1296ec7433db7ecd1))

- **deps**: Bump the package-updates group with 3 updates
  ([#3837](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3837),
  [`c6ead07`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c6ead07537cda3acbf75ae6197512bdf82c16ec3))

- **deps**: Bump the package-updates group with 6 updates
  ([#3834](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3834),
  [`6bdc1b8`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6bdc1b87ef8dbecb7615629a4389731c7b5f4115))

- **deps**: Bump the package-updates group with 7 updates
  ([#3836](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3836),
  [`c92a037`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c92a0371668c68a0db8b03fef24fc411dc7a0cfd))

- **deps**: Bump the package-updates group with 8 updates
  ([#3845](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3845),
  [`e71f3fb`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e71f3fb3150e08ddeaea1bae33fd48f72cef79b3))

- **deps**: Bump the package-updates group with 8 updates
  ([#3841](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3841),
  [`8b4466e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/8b4466e8cf1173eced9391bbd77f80a34104b3f5))

- **deps**: Bump urllib3 from 2.7.0 to 2.8.0
  ([#3838](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3838),
  [`d294b01`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d294b011af058664cb34dd71ace3ac3f48a0963c))

### Features

- Add partial indexes for published and updated
  ([#3852](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3852),
  [`107b087`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/107b0872c957688288b82d92307755491b0209c2))

- Add partial indexes for published and updated timestamps
  ([#3853](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3853),
  [`2eea101`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/2eea1015fb9c92c4a94dbf2f4f594945f0f20e73))

- Configure persistent database connections with connection max age
  ([#3855](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3855),
  [`6cc243b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6cc243b7e3bbc2d554d874c98a95ee5d570bc20e))

- Implement caching for pagination count to optimize query perf
  ([#3854](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3854),
  [`b8c7c41`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b8c7c418d2c34d765f1243accdea7142c0cc9fae))

- Optimize query performance by adding prefetching
  ([#3851](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3851),
  [`e43109c`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e43109c958bf7b8fc48d2d517967c8de0b2003ce))


## v4.33.0 (2026-08-11)

### Chores

- **deps**: Bump gitpython from 3.1.55 to 3.1.58
  ([#3823](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3823),
  [`7b57dc8`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7b57dc81fee55ae6cdc1f464de6b21dc2e4a1356))

- **deps**: Bump the package-updates group across 1 directory with 15 updates
  ([#3825](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3825),
  [`6e7f4bd`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6e7f4bd2613444e7915a414f40a42ebf086a6267))

- **deps**: Bump the package-updates group across 1 directory with 3 updates
  ([#3824](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3824),
  [`f6f27ca`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/f6f27ca1254946f1ab6c90ca2f278173e5de17eb))


## v4.32.0 (2026-07-30)

### Chores

- **deps**: Bump astral-sh/setup-uv from 8.3.2 to 9.0.0 in the package-updates group
  ([#3818](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3818),
  [`a6d248e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a6d248e94a238d6ce7e1af7a63c612108ed59483))

- **deps**: Bump the package-updates group with 6 updates
  ([#3819](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3819),
  [`781b7de`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/781b7defb7982231eac7a84e0ace2141a1ac2e05))

### Continuous Integration

- Staging to main ([#3817](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3817),
  [`4b9144e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/4b9144eae2c387d7e70a7faeda0d5c7f0ba57db9))


## v4.31.0 (2026-07-26)

### Chores

- Package updates ([#3798](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3798),
  [`ff2382d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ff2382d6acd0677d93942d9f84a274a01a3a2e33))

- Package updates
  ([`6fa6db8`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6fa6db8fa45638d6a1c4dc2d1a6b356e9e2f27c4))

- Update constraints and packages
  ([#3779](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3779),
  [`5da3151`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5da3151c9e0e0b673f77a8337cb620cd524a650f))

- Updates for deps, pre-commit, dependabot
  ([`a8cf9e7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a8cf9e7f0901120982aa61833fcade22f3062ce7))

- **deps**: Bump actions/checkout from 6.0.3 to 7.0.0
  ([#3802](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3802),
  [`c1c2d98`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c1c2d983eb759882dc2840c452a1ce087752f39c))

- **deps**: Bump astral-sh/setup-uv from 8.2.0 to 8.3.1
  ([#3808](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3808),
  [`96e41fd`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/96e41fd4d9f4e45ef05683212895ddb3c4328c93))

- **deps**: Bump django from 5.2.12 to 5.2.13
  ([#3777](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3777),
  [`b0db9f5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b0db9f504e0bd7dd8757c3c349f15b6a278733f4))

- **deps**: Bump docker/build-push-action from 7.2.0 to 7.3.0
  ([#3806](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3806),
  [`18d162c`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/18d162ca55eb23c07bf699e9db20dcd673d0e939))

- **deps**: Bump docker/setup-buildx-action from 4.1.0 to 4.2.0
  ([#3807](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3807),
  [`3d1de1e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3d1de1e08eefa2054e55d5925a9dc311cac96ed1))

- **deps**: Bump gitpython from 3.1.50 to 3.1.54
  ([#3811](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3811),
  [`ea62b69`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ea62b69b22c1e0025e058a54ee88d365d5345cda))

- **deps**: Bump mikepenz/action-junit-report from 6.4.1 to 6.4.2
  ([#3803](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3803),
  [`1a40438`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1a404384242a99068f9eea1173f9e5ebd038faa6))

- **deps**: Bump the package-updates group across 1 directory with 3 updates
  ([#3815](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3815),
  [`ab330c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ab330c5fb15b6c49a7b496130ecdb18453029495))

- **deps**: Bump the package-updates group with 2 updates
  ([#3813](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3813),
  [`b99572e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b99572e38b9b0cee452f79f732a32b8e67764d11))

- **deps**: Bump urllib3 from 2.6.3 to 2.7.0
  ([#3793](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3793),
  [`c44e691`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c44e69171e6948196b5c1863f71b7d00453bd2b3))

### Features

- Move to pyrefly ([#3781](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3781),
  [`3cbd865`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3cbd86549cc50d8b62ff14724d5b6911c5e1e05b))


## v4.30.2 (2026-04-05)

### Bug Fixes

- Add indexes to model fields
  ([#3775](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3775),
  [`a239067`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a2390675a0f4ee7c1578cc3fcc2ce028f77c2cbf))


## v4.30.1 (2026-04-04)

### Bug Fixes

- Use select_related for author socials to stop flooding db connections
  ([#3774](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3774),
  [`3b11124`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3b11124f8b0db080080c3722186a56daa19ca215))


## v4.30.0 (2026-04-04)

### Bug Fixes

- Add prefetch for authors__socials to fix N+1 query issue
  ([#3773](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3773),
  [`3dba9f7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3dba9f7e285e3a8dbd94f96ab13cdf8d7654ae24))

### Chores

- **deps**: Bump actions/create-github-app-token from 2 to 3
  ([#3769](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3769),
  [`cd8a783`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/cd8a7834f801c3c1bdba615adc669f75ce0f9d80))

- **deps**: Bump django from 5.2.11 to 5.2.12
  ([#3766](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3766),
  [`9f90ad0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9f90ad022e2cb0edbb367c63ebcd32230405fe5f))

- **deps**: Bump docker/build-push-action from 6 to 7
  ([#3767](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3767),
  [`ebc7096`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ebc709653efc3c44553b4f19b8b4814c8317dd7a))

- **deps**: Bump docker/setup-buildx-action from 3 to 4
  ([#3768](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3768),
  [`d8ab35d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d8ab35d44c83a6b05813dd5e15223becb8d48820))

- **deps**: Bump pygments from 2.19.2 to 2.20.0
  ([#3772](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3772),
  [`c10f577`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c10f577b6d5125e292b122d3c5208a85cd14e6b7))

- **deps**: Bump requests from 2.32.5 to 2.33.0
  ([#3771](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3771),
  [`750687b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/750687beffce2bae58530d80ec141af8bf5d660a))


## v4.29.0 (2026-02-05)

### Chores

- Staging to main ([#3762](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3762),
  [`85aca53`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/85aca53597e0e148bd39e0ce02cfbceb3060207c))

- **deps**: Bump django from 5.2.10 to 5.2.11
  ([#3761](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3761),
  [`ca9b070`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ca9b0706a5da0b17ed8cbfd3b35c7c1332c0531b))


## v4.28.0 (2026-01-29)

### Chores

- **deps**: Bump actions/checkout from 5 to 6
  ([#3740](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3740),
  [`ba999f0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ba999f0c0562b0f476d6c8e85883d7755fc5559f))

- **deps**: Bump the package-updates group across 1 directory with 10 updates
  ([#3750](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3750),
  [`7160e10`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7160e10d7f98ed3a2f906071858f1009f73c9405))

- **deps**: Bump the package-updates group across 1 directory with 10 updates
  ([#3744](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3744),
  [`cd58ce1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/cd58ce17b21f654918055972485741be30d6c8d1))

- **deps**: Bump the package-updates group across 1 directory with 7 updates
  ([#3748](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3748),
  [`7968ed3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7968ed3ea80019990c99f52ad9016d56e3338dc6))

- **deps**: Bump the package-updates group with 4 updates
  ([#3742](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3742),
  [`5da770a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5da770a3ad07663130450201020df0bc6dae3e67))

- **deps**: Bump the package-updates group with 5 updates
  ([#3745](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3745),
  [`277789d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/277789d3fbefb20e6bb3a79fb4e2606c56c5a6df))

- **deps**: Bump the package-updates group with 6 updates
  ([#3741](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3741),
  [`74c6342`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/74c6342253f0df6d22dae1070c6e616f4d986786))

### Continuous Integration

- Release staging to main ([#3759](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3759),
  [`37fbd05`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/37fbd053ea3a60a9b137821d9b7d81caf08a94b3))

### Features

- Switch to json logging ([#3754](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3754),
  [`81f97f4`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81f97f47198648d06ba070877ef324644f035fc4))


## v4.27.0 (2025-11-14)

### Chores

- Staging ([#3739](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3739),
  [`12652e3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/12652e3eaaa8a0418ee4b4b5070cb6d0940c1189))

- **deps**: Bump astral-sh/setup-uv from 6 to 7
  ([#3727](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3727),
  [`3c5078a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3c5078aee715e39e5efc99c9351b244c1f1bce25))

- **deps**: Bump mikepenz/action-junit-report from 5 to 6
  ([#3732](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3732),
  [`0522662`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/052266211964f9cf94d440231b3f7bd6b1ec623a))

- **deps**: Bump the package-updates group across 1 directory with 6 updates
  ([#3734](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3734),
  [`ecc472d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ecc472d93e9d1702e0adfb301e7cb6da6b225ee4))

- **deps**: Bump the package-updates group across 1 directory with 8 updates
  ([#3730](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3730),
  [`b8765c4`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b8765c49366a62188c4f7ea7b5e4682317fc46a7))

- **deps**: Update pre-commit hooks to latest versions
  ([#3736](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3736),
  [`9e9f403`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9e9f4038d9fcf1032e590bdb48d7aaaee291ea52))

### Refactoring

- Move to dependency groups ([#3735](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3735),
  [`6fa6614`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6fa6614d9923c9a1f0a86aa0e7f1f3a3415c6d37))


## v4.26.0 (2025-09-25)

### Build System

- Merge staging to main ([#3724](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3724),
  [`d2f7a5a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d2f7a5abc0c992032869f91f096cfcbca04bdfd8))

### Chores

- **deps**: Bump the package-updates group with 3 updates
  ([#3720](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3720),
  [`233bc81`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/233bc81b32f168de8012969af438ed32d4d5ef35))

- **deps**: Bump the package-updates group with 5 updates
  ([#3719](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3719),
  [`98b1d6b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/98b1d6bcc61a61c57791301404c1c3c394373f76))

### Features

- Integrate OpenTelemetry for enhanced tracing and monitoring
  ([#3721](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3721),
  [`f51c853`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/f51c853472dbdd42fd549ea26daf2520da09fdc0))


## v4.25.1 (2025-09-11)

### Bug Fixes

- Socials object could be null
  ([#3718](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3718),
  [`e398e7f`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e398e7f61d5fc86de742efccd836dd7596235fbc))


## v4.25.0 (2025-09-08)

### Chores

- Package updates ([#3716](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3716),
  [`9b8d0b0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b8d0b0de397033e88355e764755bd4d22459506))

- **deps**: Bump boto3 in the package-updates group
  ([#3715](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3715),
  [`ded3065`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ded30651c14a802ac7416d76a07d7f3b488d8bbc))


## v4.24.0 (2025-08-20)

### Bug Fixes

- Cache settings ([#3707](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3707),
  [`0df0571`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/0df057120c554070722cb61082fbe04ad49650eb))

- Manually update the version to sync it with the tags
  ([#3712](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3712),
  [`c10b314`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c10b314d13cd8239b4fcd2dccdb0c4b424371e0c))

- Mypy error ([#3701](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3701),
  [`21c4ba9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/21c4ba920ba5e45cd12c48f3aae91197c53677d4))

- Set num_proxies to be used by drf
  ([`36741cd`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/36741cd98a50d2b9186cea1de35a0a80e4ce860f))

- Update semantic release branch match from production to main
  ([#3711](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3711),
  [`31dd00d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/31dd00d810891af5d6e27ad9778080b59b7e1a4c))

- Update the docstring ([#3701](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3701),
  [`21c4ba9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/21c4ba920ba5e45cd12c48f3aae91197c53677d4))

### Chores

- Revert "feat: add options to force version bumps in release workflow (#3713)"
  ([#3714](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3714),
  [`9c3daf6`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9c3daf6fe0769e8a317bb3ffafe9de232c569735))

- Update mypy config ([#3701](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3701),
  [`21c4ba9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/21c4ba920ba5e45cd12c48f3aae91197c53677d4))

- Use the x_forwarded_for header
  ([#3702](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3702),
  [`31b144a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/31b144a053afb1238a861d3dbcf2ae548894ac47))

- Use the x_forwarded_for header
  ([`de2ffde`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/de2ffdefc601092f94a0f6f01a5a2c2438cee149))

- **deps**: Bump actions/checkout from 4 to 5
  ([#3710](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3710),
  [`d25f1d9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d25f1d91892f768b576180ddf5b1a7dd1680cd06))

- **deps**: Bump the package-updates group with 4 updates
  ([#3709](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3709),
  [`e2653fa`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e2653fa46fdd6277d2a2ae078259cd00ec71a3ba))

### Continuous Integration

- Auto deploy on specific branches
  ([`f724fb0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/f724fb0590b64625d41a3bfea1d76ff6840626e6))

- Merge prod back into main
  ([`31b144a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/31b144a053afb1238a861d3dbcf2ae548894ac47))

- Restore original release flow
  ([`e1bef16`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e1bef16b76495615b5b66912a25d351c3527d55a))

### Features

- Add and enable cachalot ([#3708](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3708),
  [`3083b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3083b8a8098c08c117ad44bf235df3102f344377))

- Add audited field ([#3701](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3701),
  [`21c4ba9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/21c4ba920ba5e45cd12c48f3aae91197c53677d4))

- Add audited field to the admin
  ([#3701](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3701),
  [`21c4ba9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/21c4ba920ba5e45cd12c48f3aae91197c53677d4))

- Add options to force version bumps in release workflow
  ([#3713](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3713),
  [`85d2cd1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/85d2cd1a9fd5e3ca70397dbb32b44ded26e9a2ea))

- Batch update the audited field
  ([#3701](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3701),
  [`21c4ba9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/21c4ba920ba5e45cd12c48f3aae91197c53677d4))

- Batch update the audited field to unset it
  ([#3701](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3701),
  [`21c4ba9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/21c4ba920ba5e45cd12c48f3aae91197c53677d4))


## v4.21.0 (2025-08-14)

### Bug Fixes

- Add extra secrets ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Add extra secrets ([#3696](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3696),
  [`5291223`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5291223a76607ccd2fbf8b055721dcff4187d9a5))

- Add static url setting ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Add static url setting
  ([`9c73985`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9c739855bc7919a35176ced2994282a8a9f8902d))

- Enable private registries ([#3689](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3689),
  [`e1ac42a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e1ac42ac47270e1aed34c38785f52b645cf11415))

- Fix ll syncs ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Make http errors a bit more clearer
  ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Make http errors a bit more clearer
  ([#3698](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3698),
  [`38112b0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/38112b00d7cb47a40f5b33498298fcb24c29fd2e))

- Run the command from the correct working dir
  ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Static configs ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Static configs ([#3695](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3695),
  [`6b48bef`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6b48bef170c67ce1863eae340edcb0f31b16a4dd))

- Update launch and event endpoint urls and configs
  ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Update launch and event endpoint urls and configs
  ([#3698](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3698),
  [`38112b0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/38112b00d7cb47a40f5b33498298fcb24c29fd2e))

- Update the workdir ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Update the workdir
  ([`16b1ef8`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/16b1ef807753455ed33c746ee7311a79e2ed4e7a))

### Chores

- Add new version variable definition
  ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Add private regstries
  ([`a1a9a88`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a1a9a888ae5a247af396dda6396f73901eb9bd5b))

- Add private regstries
  ([`5a2f490`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5a2f4903a470ee6bb18d37283ac4fa81dbee0437))

- Add some logging ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Add some logging ([#3698](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3698),
  [`38112b0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/38112b00d7cb47a40f5b33498298fcb24c29fd2e))

- Cleanup renovate
  ([`e4f987e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e4f987e2bd562935af198edf7abc2d41b4cd8623))

- Fix launch sync ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Fix launch sync ([#3698](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3698),
  [`38112b0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/38112b00d7cb47a40f5b33498298fcb24c29fd2e))

- Introduced new version as we're not using a build backend anymore
  ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Lock update ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Make resolution more efficient
  ([`26cf43c`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/26cf43c3b2a447166df4631a032a8bd9fdfcbb10))

- Pin dependencies based on the django version
  ([`3f674d9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3f674d967d13a1e66610c0ffab1c4cacb6585d76))

- Remove .vscode configs
  ([`9aa094f`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9aa094f41b7b3700f2383a609f2978cec08731b4))

- Removed unused variables ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Set python 3.13 ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Test building the docker image as well
  ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Update dockerfile, set python 3.13
  ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Update pre-commit ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Update statics and secrets ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))

- Update the docker image to use python 3.13
  ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Update the dockerfile since we're not installing the project anymore
  ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Update to djagno 5.2 ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Updated deprecated commit parser
  ([#3692](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3692),
  [`d9105c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d9105c5e19c79b85fd00a54b838b582f3945999c))

- Use direnv
  ([`6af78dd`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6af78dd3b6886c33921b2706a487c09b925df5ca))

- **deps**: Bump the package-updates group with 3 updates
  ([#3693](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3693),
  [`b655e09`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b655e09043b31672e90552d324c1f5f6cff19908))

### Continuous Integration

- Merge beta back into main ([#3700](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3700),
  [`9b043d0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9b043d02353270d9d8336987ba3e035ef826b58f))


## v4.20.0 (2025-07-08)

### Bug Fixes

- Add uv credentials ([#3667](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3667),
  [`94db6e7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/94db6e7fee6320b45913b186038437c11f5e5a18))

- Enable private registries ([#3685](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3685),
  [`055810f`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/055810fc0e964609597fffe86a757b88dde71c01))

- Enable private registries
  ([`2592e7e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/2592e7e263b98a0819fc3c75e539bd01c0b64990))

- Only update within specified range
  ([`eac6a90`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/eac6a90ba1314810e5308de4e7df33fcbc343f6e))

- Only update within specified range
  ([#3681](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3681),
  [`8f13be2`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/8f13be283b0c6d6beb7aeecfc9b848be6e5ed54f))

- Only update within specified range
  ([#3675](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3675),
  [`fac8c65`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/fac8c65042607c1996795ad707e5ccd55d67f2e3))

### Build System

- Update all packages ([#3687](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3687),
  [`fb0423d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/fb0423d162a6ffbf3ffbd188237fcd173117a343))

### Chores

- Config renovate ([#3675](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3675),
  [`fac8c65`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/fac8c65042607c1996795ad707e5ccd55d67f2e3))

- Update renovate.json5 ([#3677](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3677),
  [`90180f9`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/90180f9674f726c750c40163be8e6b6a2825f407))

- **config**: Migrate config renovate.json5
  ([#3682](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3682),
  [`fd88e9e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/fd88e9ef2a16ed9405f1e7dc6f1a82b1b28a2531))

- **deps**: Bump actions/create-github-app-token from 1 to 2
  ([`bb4f3fe`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/bb4f3feef6d8de9a4a5e5740fd2df036540813e4))

- **deps**: Bump astral-sh/setup-uv from 5 to 6
  ([`49d0c68`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/49d0c685c0404f515e4e14f48811f32fd8543f09))

- **deps**: Update astral-sh/setup-uv action to v6
  ([#3669](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3669),
  [`ae48aad`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ae48aada17f781692e72140040732ae95841f05b))

### Continuous Integration

- Merge beta to main
  ([`471624a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/471624a5e56bc8a03a2d21a548d64d99d395357a))

### Features

- Switch to renovate ([#3663](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3663),
  [`471624a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/471624a5e56bc8a03a2d21a548d64d99d395357a))

- Switch to renovate
  ([`471624a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/471624a5e56bc8a03a2d21a548d64d99d395357a))


## v4.19.0 (2025-03-18)

### Bug Fixes

- Update CSRF_TRUSTED_ORIGINS type annotation to list[str]
  ([`9c943a3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9c943a33f5419a95ff36d4ac20e637c66c146546))

### Chores

- Update pre-commit dependencies to latest versions
  ([`99373ff`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/99373ffd388633a4b85f14d17dbaf8610de4f4fc))


## v4.19.0-rc.1 (2025-03-18)

### Bug Fixes

- Move beta directive up
  ([`7b002e2`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7b002e266cef0c9247295d6d7270d4a940cfe295))

- Update snapy version to 4.18.0
  ([`6ff350b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6ff350b1bcafa6b4578c5a39062435ddfb66fe73))


## v4.18.0 (2025-01-21)

### Chores

- Package updates
  ([`8182a9e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/8182a9eeae9eb613208d1343879b527c2be007e7))


## v4.18.0-rc.7 (2025-01-21)

### Chores

- Bandit rule 101 fix
  ([`3c36dbf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3c36dbf83ad723d92a9e0b90ae7ff56acf5b8bca))

- Update snapy package version to 4.18.0rc6
  ([`87a6aae`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/87a6aaedf40fa51d0d1a32fc4fbebd5da44c724c))

### Continuous Integration

- Add mypy check back to tests workflow
  ([`38fd632`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/38fd632dc3e892d98076be2e4e2f0950a9bb6101))

- Comment out sensitive environment variables in pyproject.toml
  ([`bd92b31`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/bd92b314414980c7985d671854dede1ef6a1f3b9))

- Remove mypy check from tests workflow in prep for pyright/pylance
  ([`3e37b5b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3e37b5bd9dee8946439240f6f0c88d321832f022))

### Documentation

- Ruff fixes
  ([`f2f5025`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/f2f502586a6cd41b6b4654dbe14cc565b83b74ae))

### Features

- Add peek-python and its dependencies to project configuration
  ([`b9a6dfc`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b9a6dfc859196074ddea2093fb3120ef0c5321f7))

### Refactoring

- Add environment variables for S3 static files, throttling, and caching settings
  ([`b7283f3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b7283f3273c31234ffd6e45b78402a212a46f4b0))

- Convert URLs and image URLs to strings in article, blog, and report creation
  ([`ae83f92`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ae83f92a40c30c6916206e5b70b0dc3633679845))

- Remove pytest-env dependency from project configuration
  ([`c12f6a1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c12f6a13584a827896ede40b14a4ab78de74d9ac))

- Remove unused Redis service from tests workflow
  ([`19f9455`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/19f9455612b887ba13bd741483e5334610388a9d))

- Update test_get_single_report to use named argument for clarity
  ([`ca2bd2e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ca2bd2e5bfd815813b225be384013e68c623f447))

- Update throttling and caching settings for DEBUG mode
  ([`63f31da`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/63f31dae599d9d7bdb95d27ef30812daef315039))


## v4.18.0-rc.6 (2025-01-16)

### Chores

- Cleanup env variables
  ([`292ff7d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/292ff7dc8c80cd031d768243bce475be29b32f25))

- Package maintenance
  ([`b82f28d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b82f28d559dc2f7526a64575cb6cd60fb17a3f1e))

- Register Socials model in admin panel
  ([`adcf83e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/adcf83eb5b45c212f6b63705d3a0f9bf261df09b))

### Features

- Add fields for bluesky, linkedin, and mastodon to socials model
  ([`6bcc545`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6bcc54507da82f68720abde497cadac1dba1c1fc))

- Add linkedin, mastodon, and bluesky fields to socials serializer
  ([`d6a49c1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d6a49c16d22f4e1b1a1bd7e8fa4b5f356c89a019))

- Add name field to socials model and update migration
  ([`062f111`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/062f111e28084c6a253a46aee5fed36e0dcdeb6b))

- Add X_FRAME_OPTIONS setting for enhanced security
  ([`6df602e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6df602ef8e836d4c20efa635810cb36e6314f3e2))

### Testing

- Remove benchmark markers from article, info, and reports endpoint tests
  ([`d227551`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d22755107322e97e1fe3341f59e5427a818daae5))


## v4.18.0-rc.5 (2024-12-24)

### Chores

- Enable DEBUG mode in GitHub Actions workflow
  ([`f119885`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/f11988591bff600ef4c702ddd62806e4f8d6af11))

- Remove the static version during testing
  ([`bfed4cd`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/bfed4cd980586b61ade61e6981882680e5832f03))

- Use DEBUG when testing
  ([`8366f98`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/8366f9818e06fda1f13e8b3482ba8416ed1f4430))

- **deps**: Bump astral-sh/setup-uv from 4 to 5
  ([`dc46b81`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/dc46b81b17ea43c897453d0d926a34ca68ce3462))

### Features

- Add author and their socials
  ([`6838bfb`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6838bfb80b96b462e6d3ec52194df5c956ae3f90))

- Add authors from the import to the article models
  ([`af0c110`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/af0c110d6e7bb882f82d67d9a3619a5c5dd55537))

- Add VSCode settings for pytest configuration
  ([`6d0d03e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/6d0d03e80212e0cb6a5d59611d9c509744b022c8))

- Disable request throttling during testing
  ([`c4dd2b6`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c4dd2b6121a8429106070b84eca87dcc482227a1))

- Only use cache when not in DEBUG
  ([`f5668f3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/f5668f36238b6e754a2404eb7e4767f1e33c2e42))

- Update version assertion in test_info_endpoint to use dynamic version retrieval
  ([`5517022`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5517022f14402bf1043c2f76780f11fb40cdc597))

- **admin**: Untested attempt at adding thumbnails and authors to the NewsItem admin lists
  ([`03680e6`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/03680e6cbc7463de61334d1bcf85232e1fe56af2))

### Testing

- Skip failing version test during testing phase
  ([`41134d5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/41134d549b57133376914c7357fb4664d61235ed))


## v4.17.2 (2024-12-17)

### Bug Fixes

- Correct debug toolbar URL
  ([`92bf69c`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/92bf69c741331de5dea66fc1770ab4d6b0dbb213))

- Update harvester for correct url quotation
  ([`9f8fae6`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9f8fae6cbf74784b8028dcbc874d55677a1efd26))

### Features

- Add authors to the news items
  ([`3b6cec7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3b6cec79105d796a79e499ae53240000454bfaf4))


## v4.18.0-rc.4 (2024-12-13)

### Features

- Conditionally include debug toolbar middleware and URLs in development mode
  ([`3fc5178`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3fc5178bed8c69ebe3e500a3a5092c844fd6dc4f))


## v4.18.0-rc.3 (2024-12-13)

### Features

- Conditionally add debug toolbar to installed apps in development mode
  ([`2338cc7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/2338cc7513c67b49d58611b812bd5e0a53aa1c19))


## v4.18.0-rc.2 (2024-12-13)

### Features

- Add debug toolbar to installed apps in development mode
  ([`217d83b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/217d83b86452b8a6fb2d5e326779a96a880b4049))


## v4.18.0-rc.1 (2024-12-13)

### Features

- Add cache health check to startup probe
  ([`18abba4`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/18abba4f4b0eec582f5ecd3619431ab8fe78b4d3))

- Add django-debug-toolbar for improved debugging support
  ([`eeeda3c`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/eeeda3cf28ba3a46a1389083671d875118e31e88))

- Add GraphQL support information to API description
  ([`d63137d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d63137d368d7786b5c877d7fd2648fd73b934251))

- Add launch configuration for debugging Django app in VSCode
  ([`1379a8d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1379a8d421e9139c6a4348aba0e16a311281cada))

- Add throttling configuration for API requests
  ([`9d71be1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9d71be10c676e8fdaf8ecf606d7848a7c24b599d))

- Update API throttling settings to limit anonymous requests to 5 per second
  ([`58a4761`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/58a47616e36c5f440396bede342b40a5392d37d9))


## v4.17.1 (2024-12-05)

### Bug Fixes

- Add order_by to queryset
  ([`e96ca9b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e96ca9b65b790af4b5200855b2f2af205308ab0a))

### Features

- Add Redis support and middleware configuration
  ([`a139e06`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a139e064fb29d538c7dca137c1141d54d032b7ed))


## v4.17.0 (2024-12-03)

### Chores

- Set the default ordering for graphql
  ([`66f61db`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/66f61db8d7cc7b63d8f62430fa076ceae78059d2))

- Url cleanup
  ([`241e0d1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/241e0d16a91ba9fdbdbf45974d804ed486d7081f))

### Features

- Move admin to non-v4 url
  ([`f1e931f`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/f1e931f027f031b97d1d81a2e1c8b4f50be97d10))

- Move admin to non-v4 url
  ([`1e3959c`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1e3959cfe46efb0664c19d9f7a704c47c086859f))


## v4.17.0-rc.1 (2024-12-02)

### Bug Fixes

- Remove ordering from all_articles query in GraphQL schema
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Update commit message format for semantic release
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Update STATIC_ROOT and add STATICFILES_DIRS for improved static file handling
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

### Chores

- Cleanup for re-release
  ([`773d764`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/773d764c2d4728efd31f8334569b6354d24ba053))

- Ignore type beceause it's not available
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Merge beta to main ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Package updates ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Remove unused pika-stubs ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Sync pyproject ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Update harvester to 0.10.0 ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- **deps**: Bump astral-sh/setup-uv from 3 to 4
  ([#3636](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3636),
  [`1e4de33`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1e4de33b9cb8a74c980fb42dcc3909c5e9deca0a))

- **deps**: Bump WyriHaximus/github-action-helm3 from 4.0.1 to 4.0.2
  ([#3635](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3635),
  [`eb57250`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/eb5725082c2b3774196672b318538527fad353fd))

### Features

- Add GitHub Actions workflow for semantic release
  ([#3631](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3631),
  [`63556ea`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/63556ea8e5aa82ba51a6611650472e4f32f3de6c))

- Add graphql ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Add GraphQL support with schema and queries for articles, blogs, and reports
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Add NewsSite type to GraphQL schema and fix typo in LaunchType fields
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Add Python Semantic Release
  ([#3631](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3631),
  [`63556ea`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/63556ea8e5aa82ba51a6611650472e4f32f3de6c))

- Added commitizen ([#3631](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3631),
  [`63556ea`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/63556ea8e5aa82ba51a6611650472e4f32f3de6c))

- Added config for commitizen
  ([#3631](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3631),
  [`63556ea`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/63556ea8e5aa82ba51a6611650472e4f32f3de6c))

- Added psr config ([#3631](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3631),
  [`63556ea`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/63556ea8e5aa82ba51a6611650472e4f32f3de6c))

- Enhance article and blog queries with ordering by published date
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Extend GraphQL schema to include Launch and Event types with new queries for articles and blogs by
  news site, launch, and event
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Generate the label dynamically
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Implement GraphQL types and queries for Article, Blog, Report, Launch, Event, and NewsSite
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- Update GraphQL types to use custom filter classes for Article, Blog, and Report
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- **#3630**: Add django admin dark theme
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

- **#3630**: Django admin dark theme
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))

### Refactoring

- Remove logging configuration from settings.py
  ([#3637](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3637),
  [`b036b8a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b036b8a2a1cad75f414d5db71171d80c6b64cc07))


## v4.16.4 (2024-11-22)

### Chores

- Update harvester dependency version to 0.9.0 in pyproject.toml and uv.lock
  ([`83150a0`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/83150a07661d8a6470121b70aab9d02220579ff9))


## v4.16.3 (2024-11-21)

### Chores

- Package updates
  ([`b62599a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b62599a3e5ef185d971a5a7ebd5c780d15310f33))


## v4.16.2 (2024-11-20)

### Refactoring

- Simplify existence checks for articles, blogs, and reports by removing title filter
  ([`05748a6`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/05748a641ee26c052d63b5df6495856a0bf7aeb8))


## v4.16.1 (2024-11-19)

### Chores

- Package updates ([#3622](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3622),
  [`2ac68b8`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/2ac68b8234f463e18047df86bd76382e446586dd))

- Remove AMQP configuration from .env.example and update Dockerfile to use apt-get upgrade
  ([`82bb1b3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/82bb1b3ad12e8a1a42fa24b824d3beec75029092))

- Revert "feat: update Dockerfile to install Google Chrome and wget (#3623)"
  ([#3624](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3624),
  [`d455fef`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d455fef5197a4d42f62b1f41827057dbaf7cbbba))

- Update harvester dependency to version 0.5.0 in pyproject.toml and uv.lock
  ([#3623](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3623),
  [`dcd179d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/dcd179dee3aaaded83a25777b44c9c0e5c103d8d))

- Update harvester dependency version to 0.7.0 in pyproject.toml and uv.lock
  ([`49c2f98`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/49c2f986a00e03b75004fe874f9f86dd240955ab))

### Features

- Update Dockerfile to install Google Chrome and wget
  ([#3623](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3623),
  [`dcd179d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/dcd179dee3aaaded83a25777b44c9c0e5c103d8d))

### Refactoring

- Change log level from info to debug for existing blog and report checks
  ([#3622](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3622),
  [`2ac68b8`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/2ac68b8234f463e18047df86bd76382e446586dd))


## v4.16.0 (2024-11-18)

### Bug Fixes

- Docker build ([#3621](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3621),
  [`561b279`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/561b2792d7d3a140a3898381881552c36d903075))

### Chores

- Add registry credentials inputs to setup-python action for improved security
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Add UV_INDEX_TSD credentials to GitHub workflows for enhanced security
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Add UV_INDEX_TSD credentials to GitHub workflows for enhanced security
  ([`a013715`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a013715bb71006da0fd4960b96d8b34bf745c6e5))

- Add UV_INDEX_TSD credentials to setup-python action for enhanced security
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Remove deprecated importer ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Remove unused AMQP settings from configuration
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Revert "chore: add registry credentials inputs to setup-python action for improved security"
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Revert "chore: add UV_INDEX_TSD credentials to setup-python action for enhanced security"
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Update pre-commit hooks to latest versions
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Update setup-python action for improved security and credential management
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Update UV version and action reference in setup-python action
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- **deps**: Bump mikepenz/action-junit-report from 4 to 5
  ([#3618](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3618),
  [`28a0543`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/28a0543929aca9db1c51d8ec0695139da2e39324))

### Features

- Add harvester & django-admin commands
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Add harvester dependency and configure uv sources
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Add logging configuration to settings
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Add repository credentials as inputs for build-image action
  ([#3621](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3621),
  [`561b279`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/561b2792d7d3a140a3898381881552c36d903075))

- Add repository credentials as inputs for build-image action
  ([#3620](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3620),
  [`cc14fe4`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/cc14fe4b7bf31eeb023ea2eb413c617012351479))

- Add the new importer app ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Add uv variables for private packages
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Enhance news processing with blog and report handling, improve logging
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Implement news processing commands with logging
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- New importer app with the harvester lib
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Optimize Dockerfile by adding multi-stage build for improved image size
  ([#3621](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3621),
  [`561b279`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/561b2792d7d3a140a3898381881552c36d903075))

### Refactoring

- Optimize news site retrieval by caching news_sites query
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Remove Celery integration and add ll commands
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Remove Makefile as it is no longer needed
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Remove timeout from client options and set it directly in httpx.Client
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))

- Remove timeout from client options to comply with security guidelines
  ([#3619](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3619),
  [`b17a498`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b17a49846eb98f4a30c980761775849fca4714c1))


## v4.15.1 (2024-11-03)

### Chores

- Remove logfire ([#3616](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3616),
  [`a73ecdb`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a73ecdb5c723d7d9e649c836d3a7696db9fbb849))

- Update dependencies for improved performance
  ([`b3e7791`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b3e77918fa253459749819b063d9648694489296))


## v4.14.1 (2024-10-11)

### Bug Fixes

- Revert "chore: move to file based version (#3612)"
  ([#3613](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3613),
  [`8f547f1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/8f547f1beb913299c939e9135153e189c35626f6))

### Chores

- Add migrate command to Makefile
  ([#3610](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3610),
  [`0c6ce30`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/0c6ce307af3c150ab416bb38458d333e99ac9248))

- Making life a bit easier ([#3609](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3609),
  [`253df3b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/253df3b6dec512e7ffd36dda320a08a3b41fe457))

- Move to file based version ([#3612](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3612),
  [`efe1153`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/efe115308501d033e8738495f3af82ea9b9504ea))

- Src layout ([#3609](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3609),
  [`253df3b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/253df3b6dec512e7ffd36dda320a08a3b41fe457))

- Update django-stubs-ext to version 4.2.7
  ([#3611](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3611),
  [`2404866`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/2404866202ccf4da93f0c2c0cd1341a6d7a6a0e5))

- Update Dockerfile to use uv for project dependencies
  ([#3606](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3606),
  [`81c7c60`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81c7c603f566142646912fb805ae33eb8171ccd8))

- Update project configuration and dependencies
  ([#3612](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3612),
  [`efe1153`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/efe115308501d033e8738495f3af82ea9b9504ea))

- Update project name to "snapy"
  ([#3606](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3606),
  [`81c7c60`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81c7c603f566142646912fb805ae33eb8171ccd8))

- Update project name to "spaceflightnewsapi"
  ([#3606](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3606),
  [`81c7c60`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81c7c603f566142646912fb805ae33eb8171ccd8))

- Update pytest configuration and add pythonpath to pyproject.toml
  ([#3612](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3612),
  [`efe1153`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/efe115308501d033e8738495f3af82ea9b9504ea))

- Update Python version in production and staging workflows
  ([#3606](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3606),
  [`81c7c60`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81c7c603f566142646912fb805ae33eb8171ccd8))

- Update test workflow and mypy configuration
  ([#3612](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3612),
  [`efe1153`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/efe115308501d033e8738495f3af82ea9b9504ea))

- Update version in pyproject.toml using inputs.version
  ([#3606](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3606),
  [`81c7c60`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81c7c603f566142646912fb805ae33eb8171ccd8))

- Update version in src/version.py
  ([#3612](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3612),
  [`efe1153`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/efe115308501d033e8738495f3af82ea9b9504ea))

- Update workflows to use uv ([#3606](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3606),
  [`81c7c60`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81c7c603f566142646912fb805ae33eb8171ccd8))

- Update workflows to use uv for dependency management
  ([#3606](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3606),
  [`81c7c60`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81c7c603f566142646912fb805ae33eb8171ccd8))

### Features

- Add profiles to docker-compose services
  ([#3609](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3609),
  [`253df3b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/253df3b6dec512e7ffd36dda320a08a3b41fe457))

- Going to a src layout ([#3609](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3609),
  [`253df3b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/253df3b6dec512e7ffd36dda320a08a3b41fe457))

- Start using uv ([#3606](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3606),
  [`81c7c60`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/81c7c603f566142646912fb805ae33eb8171ccd8))

### Refactoring

- Remove CodSpeed benchmark workflow
  ([#3609](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3609),
  [`253df3b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/253df3b6dec512e7ffd36dda320a08a3b41fe457))

- Remove unnecessary VSCode configuration files
  ([#3609](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3609),
  [`253df3b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/253df3b6dec512e7ffd36dda320a08a3b41fe457))

- Update Dockerfile to include src directory
  ([#3609](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3609),
  [`253df3b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/253df3b6dec512e7ffd36dda320a08a3b41fe457))

- Update exclude path for ruff linting
  ([#3609](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3609),
  [`253df3b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/253df3b6dec512e7ffd36dda320a08a3b41fe457))


## v4.14.0 (2024-09-16)

### Chores

- **deps**: Bump the package-updates group with 3 updates
  ([#3605](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3605),
  [`5f78229`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5f78229457832f9db8323bdeaf86f567bb52adda))

### Features

- Add environment variable for Sentry environment
  ([#3604](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3604),
  [`86ab9e2`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/86ab9e2811aed05b7939d233f00a67b2eaaa2a31))


## v4.13.0 (2024-09-13)

### Chores

- Remove unused psycopg2_binary packages
  ([#3586](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3586),
  [`5cac9f3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5cac9f3d87a5130dfe82ea2155f4d0b181a486c4))

- **deps**: Bump the package-updates group with 4 updates
  ([#3586](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3586),
  [`5cac9f3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5cac9f3d87a5130dfe82ea2155f4d0b181a486c4))

- **deps**: Bump the package-updates group with 4 updates
  ([#3602](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3602),
  [`b08ab11`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b08ab1120875ec8aa8549cd5cb8c6bdad488edfd))

- **deps**: Bump the package-updates group with 4 updates
  ([#3601](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3601),
  [`af0346b`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/af0346b74c132d5a0f5cbdf55797eae615ce9ac2))

- **deps**: Bump the package-updates group with 6 updates
  ([#3586](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3586),
  [`5cac9f3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5cac9f3d87a5130dfe82ea2155f4d0b181a486c4))

- **deps**: Bump the package-updates group with 6 updates
  ([#3603](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3603),
  [`d3530d6`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d3530d6252034ddf05413b56e5ac86ff148b854a))

- **deps**: Update logfire to version 0.51.0
  ([`24023bc`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/24023bce0e18843c8b76246b78c08a4f8c01f69d))

### Features

- Add health checks ([#3586](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3586),
  [`5cac9f3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5cac9f3d87a5130dfe82ea2155f4d0b181a486c4))

### Refactoring

- Optimize code for better performance
  ([#3586](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3586),
  [`5cac9f3`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5cac9f3d87a5130dfe82ea2155f4d0b181a486c4))


## v4.12.3 (2024-08-23)

### Chores

- **deps**: Bump the package-updates group with 4 updates
  ([#3600](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3600),
  [`3e74c91`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3e74c9124bc54982242caf8b12db410353403260))


## v4.12.2 (2024-08-18)

### Features

- Add lazy loading to admin ([#3598](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3598),
  [`0a1e91d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/0a1e91de40f6502399eddff48deb3496923b5c21))


## v4.12.1 (2024-08-16)

### Chores

- Revert log settings to defaults
  ([#3597](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3597),
  [`250dcc6`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/250dcc6e7ebbad00e6d5e46c3ca73dd362d314e2))


## v4.12.0 (2024-08-16)

### Chores

- **deps**: Bump django from 4.2.14 to 4.2.15
  ([#3595](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3595),
  [`5b6b1be`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/5b6b1be9d84667470db24cb38227c07f3ac0fb9c))

- **deps**: Bump the package-updates group with 6 updates
  ([#3596](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3596),
  [`86f0b94`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/86f0b94b195c78a9d9117a2d6760baf722909c75))


## v4.11.0 (2024-08-05)

### Chores

- **deps**: Bump CodSpeedHQ/action from 2 to 3
  ([#3592](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3592),
  [`3b01de5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3b01de558304183da55388d31ffa38ee7d099703))

- **deps**: Bump the package-updates group with 6 updates
  ([#3594](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3594),
  [`fefc21a`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/fefc21a479069911e805e8947a4f6784f6fd0525))

- **deps**: Bump the package-updates group with 6 updates
  ([#3591](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3591),
  [`14ad9c5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/14ad9c5f8ec7283989a9c7843d3ab88982aa6bc1))

### Features

- Favicon for admin ([#3593](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3593),
  [`9d4ddbf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9d4ddbf45db1da008862080cddfe29b4b52d9f6a))


## v4.10.0 (2024-07-24)

### Bug Fixes

- Correct pytest command ([#3585](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3585),
  [`1e76eff`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1e76eff862654670cca43cc3ce99410516ebe8e5))

### Chores

- Add benchmarking with pytest-codspeed for info and reports endpoints
  ([#3585](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3585),
  [`1e76eff`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1e76eff862654670cca43cc3ce99410516ebe8e5))

- Add CSRF_TRUSTED_ORIGINS=localhost to pyproject.toml
  ([#3585](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3585),
  [`1e76eff`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1e76eff862654670cca43cc3ce99410516ebe8e5))

- Add docstrings and cleanup ([#3590](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3590),
  [`c689638`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c68963824c07f39d9aca35395771938f8d227b5d))

- Add pytest-codspeed for benchmarking
  ([#3585](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3585),
  [`1e76eff`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1e76eff862654670cca43cc3ce99410516ebe8e5))

- Update environment variables in codspeed.yml and pyproject.toml
  ([#3585](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3585),
  [`1e76eff`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1e76eff862654670cca43cc3ce99410516ebe8e5))

- Update the name ([#3585](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3585),
  [`1e76eff`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/1e76eff862654670cca43cc3ce99410516ebe8e5))

- **deps**: Bump the package-updates group with 5 updates
  ([#3588](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3588),
  [`3c1704e`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3c1704ec868e3b747013076b2056905b33904e2b))

- **deps**: Bump the package-updates group with 5 updates
  ([#3587](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3587),
  [`67457bc`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/67457bc596ce0cd886f7a7e94b7554c3dea5744f))

### Features

- **#3589**: Optimize admin querysets
  ([#3590](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3590),
  [`c689638`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/c68963824c07f39d9aca35395771938f8d227b5d))


## v4.9.1 (2024-07-11)

### Chores

- Update deployment workflows to use GITHUB_TOKEN instead of CR_PAT
  ([`ebc38e7`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/ebc38e7b3057c5ebb92b4b832047f3f338030fe0))


## v4.9.0 (2024-07-11)

### Bug Fixes

- Cleanup action ([#3582](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3582),
  [`4210d35`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/4210d3533dd96131dbc43f9f8135b20368f45a8f))

- Fix version that's being tested
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

### Chores

- Add logfire library for Django logging
  ([#3583](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3583),
  [`dc0db25`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/dc0db25d30b51941a6b0183348cd72b08e9271e8))

- Add write permissions to delete_runs job in cleanup workflow
  ([#3582](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3582),
  [`4210d35`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/4210d3533dd96131dbc43f9f8135b20368f45a8f))

- Remove token from cleanup workflow
  ([#3582](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3582),
  [`4210d35`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/4210d3533dd96131dbc43f9f8135b20368f45a8f))

- Schedule cleanup tasks to run daily at midnight
  ([#3582](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3582),
  [`4210d35`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/4210d3533dd96131dbc43f9f8135b20368f45a8f))

- Update deployment workflows to use GITHUB_TOKEN instead of CR_PAT
  ([#3584](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3584),
  [`0dbfba1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/0dbfba1df3c90f753ab43d4afe025b654f007741))

- Update linters and set SECRET_KEY in tests workflow
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update LL_URL with default value in settings.py
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update Python and Poetry setup in tests workflow
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update tests workflow to include CELERY_BROKER_URL environment variable
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update tests workflow to include project installation in editable mode
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update tests workflow to include SENTRY_DSN environment variable
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update tests workflow to install project in editable mode
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update tests workflow with CSRF_TRUSTED_ORIGIN environment variable
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update tests workflow with environment variables
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- Update tests workflow with secrets and environment variables
  ([#3578](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3578),
  [`7ed7fcf`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/7ed7fcf686e7334de29c1ad226c7abb19a181089))

- **deps**: Bump certifi from 2024.6.2 to 2024.7.4
  ([#3579](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3579),
  [`430463d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/430463d05d1ea733cedd61b9668bc27543f2a788))

- **deps**: Bump django from 4.2.13 to 4.2.14
  ([#3581](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3581),
  [`4e002c2`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/4e002c24bd9e4bead2f4149569d91e78710b1a2f))

- **deps**: Bump the package-updates group with 2 updates
  ([#3580](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3580),
  [`a078bc1`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a078bc1647af364f2febb90c55a358f02f35a887))


## v4.8.3 (2024-07-02)

### Chores

- Refactor Dockerfile for improved file copying and project installation
  ([#3577](https://github.com/TheSpaceDevs/spaceflightnewsapi/pull/3577),
  [`38a5392`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/38a5392a8560b364a03459a37875f42a35d574bf))

- Update workflow name to reflect deployment to staging environment
  ([`a2ed519`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/a2ed51953cb7e5c768cecc458fee8240eede1ca5))


## v4.8.2 (2024-07-02)

### Chores

- Also commit so it gets picked up by the build context
  ([`00d2ba5`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/00d2ba5f64bb2cc09740e70edf185a9cafdac253))

- Bump version to ${{ inputs.version }}
  ([`e93ac33`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/e93ac33b5898edab1f073cf31b4c38a1803fb8a9))

- Commit through an action
  ([`3f21753`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/3f217531c8ff6f46c04fdc7af06906b5e3f8d80b))

- Copy files to temporary directory for build context
  ([`b3faf29`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b3faf29372969023c61f5f2d38ffaf6438b11dbf))

- Load all
  ([`d96d21f`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/d96d21f094ae8752392383d41adb4b6675b24df4))

- Refactor Dockerfile for improved file copying and project installation
  ([`b070e27`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/b070e27abd33fd9bfee20631d8af1c521c63df68))


## v4.8.1 (2024-07-02)

### Chores

- Remove unused files and configurations from repository
  ([`66d8d0f`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/66d8d0fb4c6223e75c815ea554bdf3580cd35a71))

- Update Dockerfile to include manage.py in file copying
  ([`cf10c86`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/cf10c864a01fbc29476eeca0fa16c9f42112a490))

- Update Dockerfile to include README.md in file copying
  ([`9f83d32`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9f83d322d4582f7dc4ea0b02fef57cad9baed79e))

- Update Dockerfile to use COPY instead of ADD for file copying
  ([`9f30a2d`](https://github.com/TheSpaceDevs/spaceflightnewsapi/commit/9f30a2de4337864ca4cd7244db419e9d833ed815))


## v4.8.0 (2024-07-01)

- Initial Release
