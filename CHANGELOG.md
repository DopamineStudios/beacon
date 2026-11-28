## [4.7.2](https://github.com/DopamineStudios/beacon/compare/v4.7.1...v4.7.2) (2026-11-28)

### Bug Fixes

* Use interaction.edit_original_response() instead of interation.message.edit() as the latter can't edit ephemeral messages ([b1e637a](https://github.com/DopamineStudios/beacon/commit/b1e637af68d64d7442cc236431c718fb45c1f8e8))

## [4.7.1](https://github.com/DopamineStudios/beacon/compare/v4.7.0...v4.7.1) (2026-11-28)

### Bug Fixes

* **utils:** Correct architectural misimplementation in confirmation views ([c70a1c0](https://github.com/DopamineStudios/beacon/commit/c70a1c034eafe1e54eb2d9edc9cdae33bc64377b))

# [4.7.0](https://github.com/DopamineStudios/beacon/compare/v4.6.5...v4.7.0) (2026-11-28)

### Features

* **views:** add parent view refresh and 1.5s delayed update to ConfirmationView (basically a built-in UI return or back feature) ([a8b32a1](https://github.com/DopamineStudios/beacon/commit/a8b32a1aaf6170ef3c8c4b75f7b6d8357155b236))

## [4.6.5](https://github.com/DopamineStudios/beacon/compare/v4.6.4...v4.6.5) (2026-10-31)


### Bug Fixes

* Remove accent colour from container of persistent monitor ([fb61fb8](https://github.com/DopamineStudios/beacon/commit/fb61fb84d25e88169ed86161b698aa379f981676))

## [4.6.4](https://github.com/DopamineStudios/beacon/compare/v4.6.3...v4.6.4) (2026-10-31)


### Bug Fixes

* Fix server count as zero by simplifying calculation logic and removing useless checks ([02ca4f6](https://github.com/DopamineStudios/beacon/commit/02ca4f671751de832f4f9b25edc5414a7c1cb3fd))

## [4.6.3](https://github.com/DopamineStudios/beacon/compare/v4.6.2...v4.6.3) (2026-10-31)


### Bug Fixes

* Resolve monitor task loop cancellation and stop button AttributeError ([b72db4f](https://github.com/DopamineStudios/beacon/commit/b72db4f430bc034ac3d10daae4acec4be6e4eca6))

## [4.6.2](https://github.com/DopamineStudios/beacon/compare/v4.6.1...v4.6.2) (2026-10-31)


### Bug Fixes

* Add command() method override to beacon_commands.Group supporting framework parameters ([1298ff2](https://github.com/DopamineStudios/beacon/commit/1298ff2db0e1e32c9b8904c8c9732091e4ebb468))

## [4.6.1](https://github.com/DopamineStudios/beacon/compare/v4.6.0...v4.6.1) (2026-10-29)


### Bug Fixes

* Fix missing import ([e389fef](https://github.com/DopamineStudios/beacon/commit/e389feff7128754ee713c335f2e9127a8cd12fb1))

# [4.6.0](https://github.com/DopamineStudios/beacon/compare/v4.5.0...v4.6.0) (2026-10-29)


### Bug Fixes

* Move FRAMEWORK_WATERMARK from beacon_commands.py to Bot class in bot.py ([4e92a2e](https://github.com/DopamineStudios/beacon/commit/4e92a2e003a037361b4b73188b0bdd91e219314f))
* Update main.py example ([4e852b6](https://github.com/DopamineStudios/beacon/commit/4e852b61d18791bd1bfac9a7c6631d4ff80278dc))
* Update user-facing Discord messages with new standard framework watermark and remove Beacon prefix ([f66ddd0](https://github.com/DopamineStudios/beacon/commit/f66ddd077715ef2d0e56a89142779bb09bf5b0f5))


### Features

* New Beacon Monitor feature ([0dcba9a](https://github.com/DopamineStudios/beacon/commit/0dcba9aab2b4a9b545b1728354dba197e699f769))
* New dynamic command link parser and mention resolution feature ([6cf5d02](https://github.com/DopamineStudios/beacon/commit/6cf5d0296efeaeb3d6bbb228bf935cca195581d6))

# [4.5.0](https://github.com/DopamineStudios/beacon/compare/v4.4.4...v4.5.0) (2026-08-08)


### Bug Fixes

* Fix error when version file isn't set ([e07095e](https://github.com/DopamineStudios/beacon/commit/e07095edae9793766d9e9d4bdf2295b1a859048d))


### Features

* New total server count display in ping embed ([8122a74](https://github.com/DopamineStudios/beacon/commit/8122a74f3f58ccd3aef7c0deaa86785b860c7696))

## [4.4.4](https://github.com/DopamineStudios/beacon/compare/v4.4.3...v4.4.4) (2026-08-01)


### Bug Fixes

* Fix order of lines in banner ([b242060](https://github.com/DopamineStudios/beacon/commit/b2420601157b81567b20162ce1ecd4148f00bfd7))

## [4.4.3](https://github.com/DopamineStudios/beacon/compare/v4.4.2...v4.4.3) (2026-08-01)


### Bug Fixes

* Fix label of force sync button ([184999c](https://github.com/DopamineStudios/beacon/commit/184999cc7358b4fd2fe61d68ed75aa34de37da28))

## [4.4.2](https://github.com/DopamineStudios/beacon/compare/v4.4.1...v4.4.2) (2026-08-01)


### Bug Fixes

* More steps! ([981048c](https://github.com/DopamineStudios/beacon/commit/981048c3fae4ad6c8221bb91345c308d43e60c10))

## [4.4.1](https://github.com/DopamineStudios/beacon/compare/v4.4.0...v4.4.1) (2026-08-01)


### Bug Fixes

* Change force sync button to sync to global instead of only the interaction guild. ([fe94e72](https://github.com/DopamineStudios/beacon/commit/fe94e7281f6e054f7d43086cca2c45a9df2bb8c3))
* Fix behaviour of load/unload button by implementing optimistic UI update philosophy ([78de0e9](https://github.com/DopamineStudios/beacon/commit/78de0e9337fc5cc6a47d312ebb3782e9d07b26a8))
* Make command descriptions shorter ([5b28ffb](https://github.com/DopamineStudios/beacon/commit/5b28ffbe2a1e3ae6070cd5c2e5f61e3974298c5c))

# [4.4.0](https://github.com/DopamineStudios/beacon/compare/v4.3.3...v4.4.0) (2026-08-01)


### Bug Fixes

* Fix error in DMs: 403 Forbidden (error code: 50003): Cannot execute action on a DM channel ([6c146ac](https://github.com/DopamineStudios/beacon/commit/6c146acf98b87102d3fc03345ea595e06b27cb5f))


### Features

* Add new "Reload Version File" button to owner dashboard ([8cade5e](https://github.com/DopamineStudios/beacon/commit/8cade5e4502b7d6eb93419d4dc16ab6c421449b0))
* Add new CPU Usage graph. ([a2c1527](https://github.com/DopamineStudios/beacon/commit/a2c1527313fd431fd173db2063272925ce6cb8da))
* Add new Memory Usage graph. ([79f51c0](https://github.com/DopamineStudios/beacon/commit/79f51c0a52e42243255e6a26c1f563e458217f5b))
* Rename `/latency graph` command to `/beacon graph` and make other changes to make the code agnostic to the type of graph, laying the foundation for the next commit. ([addf67a](https://github.com/DopamineStudios/beacon/commit/addf67af9d98beaedc90e02ee88501a1a837e9ba))

## [4.3.3](https://github.com/DopamineStudios/beacon/compare/v4.3.2...v4.3.3) (2026-07-24)


### Bug Fixes

* Simplified general error message ([912df3e](https://github.com/DopamineStudios/beacon/commit/912df3e07de8aef4394faba5723bd6a01a2025b3))

## [4.3.2](https://github.com/DopamineStudios/beacon/compare/v4.3.1...v4.3.2) (2026-07-23)


### Bug Fixes

* Fix error due to wrong permission name ([d6c5e9f](https://github.com/DopamineStudios/beacon/commit/d6c5e9f5bcc34bce13306c0a1932872ed1d093a9))

## [4.3.1](https://github.com/DopamineStudios/beacon/compare/v4.3.0...v4.3.1) (2026-07-23)


### Bug Fixes

* Add timeout member permission moderator preset ([cf760db](https://github.com/DopamineStudios/beacon/commit/cf760db1c0c7285858b4b7e6a8878246666e45cc))

# [4.3.0](https://github.com/DopamineStudios/beacon/compare/v4.2.10...v4.3.0) (2026-07-21)


### Features

* Move page number display from an extra textdisplay or footer to the label of the go-to-page button so that the button to give it a dual-functionality and remove ugly extra display of page number across all UI, including owner dashboard and pagination views. ([27d53cd](https://github.com/DopamineStudios/beacon/commit/27d53cdb58fa58a5b1461aa87b06f6b65f81d165))

## [4.2.10](https://github.com/DopamineStudios/beacon/compare/v4.2.9...v4.2.10) (2026-07-20)


### Bug Fixes

* Fix text anchor ([18279d0](https://github.com/DopamineStudios/beacon/commit/18279d0bf12f30e1b458924f30946a882304a5e4))

## [4.2.9](https://github.com/DopamineStudios/beacon/compare/v4.2.8...v4.2.9) (2026-07-20)


### Bug Fixes

* Change text anchor ([79f0a48](https://github.com/DopamineStudios/beacon/commit/79f0a481f0e1e5e819167da06833d2488cbeeafd))

## [4.2.8](https://github.com/DopamineStudios/beacon/compare/v4.2.7...v4.2.8) (2026-07-20)


### Bug Fixes

* Fix alignment of title text ([151a4c9](https://github.com/DopamineStudios/beacon/commit/151a4c97d61c20449ffdbec02931e1398658ad27))

## [4.2.7](https://github.com/DopamineStudios/beacon/compare/v4.2.6...v4.2.7) (2026-07-20)


### Bug Fixes

* Fix title font only rendering one letter ([88293ac](https://github.com/DopamineStudios/beacon/commit/88293ac5af17a888889873b0df66c35f2f155b6f))

## [4.2.6](https://github.com/DopamineStudios/beacon/compare/v4.2.5...v4.2.6) (2026-07-20)


### Bug Fixes

* Update text rendering syntax to old v3-like to fix errors (two steps forwards, one step back?) ([9d8092f](https://github.com/DopamineStudios/beacon/commit/9d8092f68418de4040a1346c4f116a30890bc44a))

## [4.2.5](https://github.com/DopamineStudios/beacon/compare/v4.2.4...v4.2.5) (2026-07-20)


### Bug Fixes

* Downgrade to second newest pillow version to avoid problems ([24dd9fa](https://github.com/DopamineStudios/beacon/commit/24dd9fac386312169733d2e17974ca3a65a21dce))

## [4.2.4](https://github.com/DopamineStudios/beacon/compare/v4.2.3...v4.2.4) (2026-07-19)


### Bug Fixes

* Finally fix font errors ([b6cb2d1](https://github.com/DopamineStudios/beacon/commit/b6cb2d19ed0cb51776df2726ca2c3a125cff8c39))

## [4.2.3](https://github.com/DopamineStudios/beacon/compare/v4.2.2...v4.2.3) (2026-07-19)


### Bug Fixes

* Im starting to lose it ([3542cdd](https://github.com/DopamineStudios/beacon/commit/3542cdd1730cea76a1d28ab0b67be78e2262638c))

## [4.2.2](https://github.com/DopamineStudios/beacon/compare/v4.2.1...v4.2.2) (2026-07-19)


### Bug Fixes

* I might lose it ([54a212b](https://github.com/DopamineStudios/beacon/commit/54a212b7a95ad072e73052cc9aa328809a923ddc))

## [4.2.1](https://github.com/DopamineStudios/beacon/compare/v4.2.0...v4.2.1) (2026-07-19)


### Bug Fixes

* Fix fallback font ([1e16213](https://github.com/DopamineStudios/beacon/commit/1e1621309a8a542477ea2d203db0bec3d9a60a79))

# [4.2.0](https://github.com/DopamineStudios/beacon/compare/v4.1.25...v4.2.0) (2026-07-18)


### Features

* I give up, reverted back to pillow from pyvips. Pillow is home. ([fe94f86](https://github.com/DopamineStudios/beacon/commit/fe94f8680f77fa916772ea486f104df68c4839fb))

## [4.1.25](https://github.com/DopamineStudios/beacon/compare/v4.1.24...v4.1.25) (2026-07-18)


### Bug Fixes

* Fix memory bloat (i am this close to losing it) ([55e2c1d](https://github.com/DopamineStudios/beacon/commit/55e2c1dfb77cf0023b0cd3dc0fd2187476b49037))

## [4.1.24](https://github.com/DopamineStudios/beacon/compare/v4.1.23...v4.1.24) (2026-07-18)


### Bug Fixes

* Fix memory bloat (final) ([66906a9](https://github.com/DopamineStudios/beacon/commit/66906a977802849fd33262535287e1a379bf1351))

## [4.1.23](https://github.com/DopamineStudios/beacon/compare/v4.1.22...v4.1.23) (2026-07-18)


### Bug Fixes

* Fix memory bloat (final, trust me) ([069c3f9](https://github.com/DopamineStudios/beacon/commit/069c3f939a5b6ea11ba79bab90b3877f02ec9f27))

## [4.1.22](https://github.com/DopamineStudios/beacon/compare/v4.1.21...v4.1.22) (2026-07-18)


### Bug Fixes

* Fix memory bloat (again) ([8f7fa9a](https://github.com/DopamineStudios/beacon/commit/8f7fa9ab4b2f3197a0cbb86ba82f364ef3c1f07f))

## [4.1.21](https://github.com/DopamineStudios/beacon/compare/v4.1.20...v4.1.21) (2026-07-18)


### Bug Fixes

* Optimise line drawing ([0e0bedd](https://github.com/DopamineStudios/beacon/commit/0e0beddf8d7d006e012c8e3eba7d0b5793f20a5f))

## [4.1.20](https://github.com/DopamineStudios/beacon/compare/v4.1.19...v4.1.20) (2026-07-18)


### Bug Fixes

* Fix memory bloat ([5f861f6](https://github.com/DopamineStudios/beacon/commit/5f861f6a48d6681149140ff5e498c2828390a07c))

## [4.1.19](https://github.com/DopamineStudios/beacon/compare/v4.1.18...v4.1.19) (2026-07-18)


### Bug Fixes

* (Hotfix) Fix error "images do not have same numbers of bands" ([1a22a5d](https://github.com/DopamineStudios/beacon/commit/1a22a5db98147002f3f65224dae1432fb34295a5))

## [4.1.18](https://github.com/DopamineStudios/beacon/compare/v4.1.17...v4.1.18) (2026-07-18)


### Bug Fixes

* (Hotfix) Fix errors caused by previous re-rewrite of generate_latency_graph function ([32e3ca0](https://github.com/DopamineStudios/beacon/commit/32e3ca0e93638c6c6b9ab553836d18ffd9d0b885))

## [4.1.17](https://github.com/DopamineStudios/beacon/compare/v4.1.16...v4.1.17) (2026-07-18)


### Bug Fixes

* Fix interaction expiring by using defer ([72e5e04](https://github.com/DopamineStudios/beacon/commit/72e5e0447fecc2105af88dd639e66fec85516992))
* Performance improvements for graph generation ([cbf55b3](https://github.com/DopamineStudios/beacon/commit/cbf55b3ab30a1fa31509b21ccae1b94a52be8efb))
* Switch to a less destructive way of registering fonts instead of overriding environment variables ([ad37476](https://github.com/DopamineStudios/beacon/commit/ad37476b9a3726764bf75e45162ec669472cca05))

## [4.1.16](https://github.com/DopamineStudios/beacon/compare/v4.1.15...v4.1.16) (2026-07-15)


### Bug Fixes

* Expose ViewPaginator through __init__.py (it got nuked before when i used tab autocomplete to add LayoutViewPaginator for some reason) ([0a12b41](https://github.com/DopamineStudios/beacon/commit/0a12b411236af48e573294c49a0ec5d140b19c89))
* resolve TypeError in command wrapper by removing guild_only kwarg and using the native [@app](https://github.com/app)_commands.guild_only() decorator. ([b384267](https://github.com/DopamineStudios/beacon/commit/b384267057c85c9b973fe3687ff02b2833e2ec2f))

## [4.1.15](https://github.com/DopamineStudios/beacon/compare/v4.1.14...v4.1.15) (2026-07-13)


### Bug Fixes

* Fix error caused by interaction.response.defer() being nested inside if not self.cached...[] check so if the graph is in cache then response isnt deferred but it still leads up to edit_original_response which wont work cuz no deffer ([d6dad1c](https://github.com/DopamineStudios/beacon/commit/d6dad1c9a099b65a64142a14f7ac68d5c33e138d))

## [4.1.14](https://github.com/DopamineStudios/beacon/compare/v4.1.13...v4.1.14) (2026-07-13)


### Bug Fixes

* Fix interaction being timed out while generating graph by using deferring (it used it before v4, but it was removed due to the aggressive caching and pre-generation but now with lazy caching, it's needed again) ([3792f34](https://github.com/DopamineStudios/beacon/commit/3792f34ad09eaf04f20c78b55a14d5b6938fd65d))

## [4.1.13](https://github.com/DopamineStudios/beacon/compare/v4.1.12...v4.1.13) (2026-07-13)


### Bug Fixes

* Fix embed formatting (for the final time, i promise) ([e5ea486](https://github.com/DopamineStudios/beacon/commit/e5ea48611c7588d55ac2c4874029bfaf4eab8132))

## [4.1.12](https://github.com/DopamineStudios/beacon/compare/v4.1.11...v4.1.12) (2026-07-12)


### Bug Fixes

* Fix error caused by trying to set pyvips to single thread ([cafcd86](https://github.com/DopamineStudios/beacon/commit/cafcd86938726e7616fdda0378b73dd23f451815))

## [4.1.11](https://github.com/DopamineStudios/beacon/compare/v4.1.10...v4.1.11) (2026-07-12)


### Bug Fixes

* Switch to lazy evaluation and TTL cache instead of wasting resources generating a graph every minute and to reduce memory usage of bots. If we generate one every minute regardless of whether the command is actually being used, resources are wasted. If we do completely on-demand like before, then we won't get the benefit of caching. Therefore, this middle ground approach, which gives best of both worlds. ([4ad9dc4](https://github.com/DopamineStudios/beacon/commit/4ad9dc453de8e01543de8f1e3261552f6c9941ef))

## [4.1.10](https://github.com/DopamineStudios/beacon/compare/v4.1.9...v4.1.10) (2026-07-12)


### Bug Fixes

* Fix formatting in ping embed (again) ([fdd027f](https://github.com/DopamineStudios/beacon/commit/fdd027f6675830199e7910641b0b4f03096cd0a8))

## [4.1.9](https://github.com/DopamineStudios/beacon/compare/v4.1.8...v4.1.9) (2026-07-12)


### Bug Fixes

* Fix formatting in ping embed ([ba000b5](https://github.com/DopamineStudios/beacon/commit/ba000b5978520103c3334d0f17ca13da69670cb4))

## [4.1.8](https://github.com/DopamineStudios/beacon/compare/v4.1.7...v4.1.8) (2026-07-12)


### Bug Fixes

* Fix shard connection gateway ([9cc3548](https://github.com/DopamineStudios/beacon/commit/9cc35489d451696d5b5dd1477896ec34e02db4da))

## [4.1.7](https://github.com/DopamineStudios/beacon/compare/v4.1.6...v4.1.7) (2026-07-12)


### Bug Fixes

* Fix on_beacon_ready never being called ([db2ce94](https://github.com/DopamineStudios/beacon/commit/db2ce941ff95e9afd9d727cee68a9953c42e8075))
* Move command registry smart sync call to on_ready from setup_hook to fix problems when using sharding ([ad36b9e](https://github.com/DopamineStudios/beacon/commit/ad36b9eb7ed8579645533ef657da26e2ec6311db))

## [4.1.6](https://github.com/DopamineStudios/beacon/compare/v4.1.5...v4.1.6) (2026-07-12)


### Bug Fixes

* Fix broken graph text ([248214a](https://github.com/DopamineStudios/beacon/commit/248214a19a215908ddd867c7faa50ef7b08f4339))
* Fix cache directory ([cf9ef9c](https://github.com/DopamineStudios/beacon/commit/cf9ef9c6d75044879b9a2f03a095d29ec9118453))

## [4.1.5](https://github.com/DopamineStudios/beacon/compare/v4.1.4...v4.1.5) (2026-07-12)


### Bug Fixes

* Add handling for when heartbeat latency is infinite due to dropping of connection, and instead replacing the latency with 999ms so that in the graph it is visible that something went wrong at that moment. ([b322f3a](https://github.com/DopamineStudios/beacon/commit/b322f3aee837fea88fafa3262340e01a514ce3c6))
* Fix fontconfig warning ([3bfa021](https://github.com/DopamineStudios/beacon/commit/3bfa021a4195c25ba880bbdd6748c2aa52b44691))

## [4.1.4](https://github.com/DopamineStudios/beacon/compare/v4.1.3...v4.1.4) (2026-07-12)


### Bug Fixes

* Fix font not loading for graphs ([867cefd](https://github.com/DopamineStudios/beacon/commit/867cefd74c99385adbe66e6f3c2795d3bf319a96))
* Update .releaserc.json [skip ci] ([64f247a](https://github.com/DopamineStudios/beacon/commit/64f247a67c9f0b2e36761b1e1209475acaa203ad))

## [4.1.3](https://github.com/DopamineStudios/beacon/compare/v4.1.2...v4.1.3) (2026-07-12)

### Bug Fixes
* Remove double call of generate_instance_id ([7ec5a72](https://github.com/DopamineStudios/beacon/commit/7ec5a72))
* Fix grey colour in terminal ([b7dfc02](https://github.com/DopamineStudios/beacon/commit/b7dfc02))
* Remove useless print statement ([2137684](https://github.com/DopamineStudios/beacon/commit/2137684))
* Make labels brighter ([0735915](https://github.com/DopamineStudios/beacon/commit/0735915))

### Documentation Changes
* Update .releaserc.json [skip ci] ([5ec499e](https://github.com/DopamineStudios/beacon/commit/5ec499e))

## [4.1.2](https://github.com/DopamineStudios/beacon/compare/v4.1.1...v4.1.2) (2026-07-12)

### Bug Fixes
* Remove ANSI escape codes from all non-print statements ([1a6f690](https://github.com/DopamineStudios/beacon/commit/1a6f690))
* Fix shard ID line display ([388a6ad](https://github.com/DopamineStudios/beacon/commit/388a6ad))
* Add check to ensure that stored cache isn't using old incompatible structure before accessing it ([86611e8](https://github.com/DopamineStudios/beacon/commit/86611e8))

### Documentation Changes
* Update changelog [skip ci] ([f30fa85](https://github.com/DopamineStudios/beacon/commit/f30fa85))
* Update .releaserc.json ([4af8ac9](https://github.com/DopamineStudios/beacon/commit/4af8ac9))

## [v4.1.1](https://github.com/DopamineStudios/beacon/compare/vv4.1.0...vv4.1.1) (2026-07-11)
* Hotfix: Remove ANSI escape codes from .log file because they aren't being rendered properly ([daddebaa](https://github.com/DopamineStudios/beacon/commit/daddebaa))
* Remove code that creates new logging processes, now everything uses self.bot.logger ([8827fd5b](https://github.com/DopamineStudios/beacon/commit/8827fd5b))
## [v4.1.0](https://github.com/DopamineStudios/beacon/compare/vv4.0.0...vv4.1.0) (2026-07-11)

### Features

* **on_beacon_ready_callback:** Add a new `on_beacon_ready_callback` hook that allows executing any arbitrary function after the bot finishes its initialization and is completely ready. ([f177046](https://github.com/DopamineStudios/beacon/commit/f177046))
* **Views & Callbacks:** Update `on_confirmation_callback` in confirmation views to natively pass the interaction context directly into the function. Additionally, refactor implementation to drop generic `args` and `kwargs` parameters in favour of expecting developers to use `functools.partial` to handle extra arguments. ([1fe9054](https://github.com/DopamineStudios/beacon/commit/1fe9054))
* **Paginator Overhaul:** Completely re-vamp `LayoutViewPaginator` to make it genuinely functional and improve the core implementation details of the base `ViewPaginator`. ([5e183be](https://github.com/DopamineStudios/beacon/commit/5e183be))
* **Visual Logging:** Update terminal and logging outputs across the framework, commands registry, and diagnostics modules to make logs visually cleaner and more beautiful. ([811071c](https://github.com/DopamineStudios/beacon/commit/811071c))

### Bug Fixes

* **Codebase Type Safety:** Resolve static analysis warnings and explicitly make the entire codebase fully type-safe across all core, extension, and utility modules. ([6c38739](https://github.com/DopamineStudios/beacon/commit/6c38739))
* **AutoShardedBot Gateway & Ping:** Add missing gateway event handling infrastructure when running the `AutoShardedBot` configurations, and expose a new shard ID status field inside the diagnostics `/ping` command embed output. ([15f51b9](https://github.com/DopamineStudios/beacon/commit/15f51b9))
* **Shard ID Calculation:** Fix an algorithmic calculation error responsible for evaluating incorrect shard ID numbers inside the diagnostic extension tracking states. ([c22e510](https://github.com/DopamineStudios/beacon/commit/c22e510))
* **Crash Prevention:** Remove an out-of-date, unused legacy import block inside `dashboard.py` that was triggering an explicit framework crash due to referencing an old name. ([9f558a7](https://github.com/DopamineStudios/beacon/commit/9f558a7))
* **Syntax Polish:** Clean up and remove a useless `>` character output string evaluated during bot lifecycle loops. ([3c82d17](https://github.com/DopamineStudios/beacon/commit/3c82d17))
* **Documentation Fixes:** Rectify a syntax typo present in the view example code snippets inside `docs/views.md`. ([f599586](https://github.com/DopamineStudios/beacon/commit/f599586))

### Documentation Changes

* General clean-ups, wording updates, and clarity improvements across the core framework documentation files. ([9595836](https://github.com/DopamineStudios/beacon/commit/9595836))
## [v4.0.0](https://github.com/DopamineStudios/beacon/compare/v3.2.6...v4.0.0) (2026-07-11)

### Features

* Add new `ConfirmationView` and `DestructiveConfirmationView` to provide UI confirmation views that trigger specific actions on execution. ([0356e56](https://github.com/DopamineStudios/beacon/commit/0356e56))
* Add custom `on_shard_ready` callback parameter to the bot mixin lifecycle. ([63c73aa](https://github.com/DopamineStudios/beacon/commit/63c73aa))
* Add ability to customise default prefix help commands instead of always disabling them globally. ([2bb3e2b](https://github.com/DopamineStudios/beacon/commit/2bb3e2b))
* Add `BeaconAutoShardedBot` class and refactor framework lifecycle logic into a mixin to natively support both standard and auto-sharded configurations. ([0b2073f](https://github.com/DopamineStudios/beacon/commit/0b2073f))
* Expose the full `discord.app_commands` namespace natively through the custom `beacon_commands` module. ([be4df7e](https://github.com/DopamineStudios/beacon/commit/be4df7e))
* Implement `app_commands.default_permissions` fallback logic to completely hide commands from unauthorized users. ([becf750](https://github.com/DopamineStudios/beacon/commit/becf750))
* Add new `@preconditions.is_bot_owner()` decorator to safely handle team ownership contexts. ([c7d7b56](https://github.com/DopamineStudios/beacon/commit/c7d7b56))
* Add `min_required` configuration arguments to the `@preconditions.has_permissions()` decorator. ([ffeb690](https://github.com/DopamineStudios/beacon/commit/ffeb690))
* Automatically enforce guild-only constraints on commands when specific checks require a guild context. ([4e696bd](https://github.com/DopamineStudios/beacon/commit/4e696bd))
* Add new Heartbeat latency rendering engine and graph. ([0c7595a](https://github.com/DopamineStudios/beacon/commit/0c7595a))
* Add a Force Sync control action to the Owner Dashboard interface. ([af9f59a](https://github.com/DopamineStudios/beacon/commit/af9f59a))
* Track bot ID strings within `sync_state.json` cache targets to safely detect client instance swaps. ([bc10097](https://github.com/DopamineStudios/beacon/commit/bc10097))
* Introduce an isolated Beacon Instance ID reference to distinguish concurrent multi-instance tracking outputs. ([3f3a817](https://github.com/DopamineStudios/beacon/commit/3f3a817))
* Implement server-side pre-rendered latency graph caching components. ([6f8246c](https://github.com/DopamineStudios/beacon/commit/6f8246c))
* Completely rewrite graph rendering infrastructure dependencies using `pyvips`. ([cf3d2f2](https://github.com/DopamineStudios/beacon/commit/cf3d2f2))
* Improve startup banner layout runtime metrics accuracy. ([e5e7550](https://github.com/DopamineStudios/beacon/commit/e5e7550))
* Implement custom framework validation workarounds to address internal `discord.py` ownership evaluation constraints. ([60bcf4d](https://github.com/DopamineStudios/beacon/commit/60bcf4d))

### Breaking Changes

* Completely discontinue and remove `mod_check` and `prefix_mod_check` decorators. ([feb70cb](https://github.com/DopamineStudios/beacon/commit/feb70cb))
* Completely discontinue and remove the built-in `aiosqlite` Discord audit/mod logging manager. ([9cb3f98](https://github.com/DopamineStudios/beacon/commit/9cb3f98))
* Update required Python version from 3.12 to pi-thon. ([1054076](https://github.com/DopamineStudios/beacon/commit/1054076))
* Rename `Bot` class to `BeaconBot` to avoid naming collisions with `commands.Bot` and explicitly establish framework identity in end-user implementations. ([0b2073f](https://github.com/DopamineStudios/beacon/commit/0b2073f))
* Rename `minimal_cacheing` to `minimal_caching`. ([6d579ab](https://github.com/DopamineStudios/beacon/commit/6d579ab))
* Remove `@preconditions.has_permissions_any()` decorator as it is now redundant. ([ffeb690](https://github.com/DopamineStudios/beacon/commit/ffeb690))
* Add new dependency `pyvips`, removing `pillow`. ([cf3d2f2](https://github.com/DopamineStudios/beacon/commit/cf3d2f2))

### Bug Fixes

* Fix typo variations within the core bot client modules. ([ff9286b](https://github.com/DopamineStudios/beacon/commit/ff9286b))
* Fix an absolute path import statement mapping failure in `__init__.py`. ([5bda23a](https://github.com/DopamineStudios/beacon/commit/5bda23a))
* Fix localized spelling typo string entries inside `minimal_caching`. ([6d579ab](https://github.com/DopamineStudios/beacon/commit/6d579ab))
* Enforce `guild_ready_timeout` constraints to assign value 0 only when minimal caching configurations are active. ([f1bb8f6](https://github.com/DopamineStudios/beacon/commit/f1bb8f6))
* Integrate explicit `round()` evaluations to accurately calculate process execution boundaries instead of arbitrary integer clipping. ([204b98b](https://github.com/DopamineStudios/beacon/commit/204b98b))
* Fix an error causing the Upload Cog button to display as disabled inside isolated direct message contexts. ([6c46ef0](https://github.com/DopamineStudios/beacon/commit/6c46ef0))
* Re-route default framework testing commands to properly utilize the integrated `beacon_commands` namespace. ([932367f](https://github.com/DopamineStudios/beacon/commit/932367f))
* Refine interaction handling fallback messages returned during evaluation errors. ([5188422](https://github.com/DopamineStudios/beacon/commit/5188422))
* Prevent duplication errors causing multiple initialization banner print loops if `on_ready` events trigger recursively. ([32fed30](https://github.com/DopamineStudios/beacon/commit/32fed30))
* Ensure internal helper tracking processes evaluate to `None` if zero version logs exist. ([16e73b8](https://github.com/DopamineStudios/beacon/commit/16e73b8))
* Fix title layout centering and typography typos on the API Latency display panels. ([5e4374f](https://github.com/DopamineStudios/beacon/commit/5e4374f))
* Remove redundant sample counter tags from graph latency text lines to conserve layout space. ([119f636](https://github.com/DopamineStudios/beacon/commit/119f636))
* Resolve tracking interface errors raised while adjusting dashboard update fields during synchronization routines. ([c5657f4](https://github.com/DopamineStudios/beacon/commit/c5657f4))

## [v3.2.6](https://github.com/DopamineStudios/beacon/compare/vv3.2.5...vv3.2.6) (2026-06-16)
### Bug Fixes

* Fixed the crash caused by improper syntax for editing message after sync is done. ([3456682](https://github.com/DopamineStudios/beacon/commit/345668296011721eb12732214acfde32dbca9b73))
* Moved sync state json file path from project folder to package's own directory to avoid cluttering the project directory. ([82eaa0b](https://github.com/DopamineStudios/beacon/commit/82eaa0b0c63a505709e6f311f13e069ac72a7b08))
* Removed logger.info(...) line from bot.py to fix double logging when performing automatic smart sync on startup. ([b75a14e](https://github.com/DopamineStudios/beacon/commit/b75a14e4ea4d8375ad10e5335a20ec12cf2acf5a))

## [v3.2.5](https://github.com/DopamineStudios/beacon/compare/vv3.2.4...vv3.2.5) (2026-06-10)
### Bug Fixes

* Fixed the info line for limitations of upload cog function always being displayed. ([0c3eae7](https://github.com/DopamineStudios/beacon/commit/0c3eae718675327c41e34edff2362d5eecb21c82))

## [v3.2.4](https://github.com/DopamineStudios/beacon/compare/vv3.2.3...vv3.2.4) (2026-06-10)
### Bug Fixes

* Fixed line breaks in `/ping` embed when secure mode is on (again) ([902e4ad](https://github.com/DopamineStudios/beacon/commit/902e4ad88f8d0edb6182162130b33dbd44f85d10))

## [v3.2.3](https://github.com/DopamineStudios/beacon/compare/vv3.2.2...vv3.2.3) (2026-06-10)
### Bug Fixes

* Fixed latency graph header text size. ([c54345a](https://github.com/DopamineStudios/beacon/commit/c54345a6d68d4972c9433196f7babe9e443f8c64))
* Fixed line breaks in `/ping` embed when secure mode is on. ([ab546a0](https://github.com/DopamineStudios/beacon/commit/ab546a0cf4f3bfb1fd5d0cc9e8a09976334ef3dd))

## [v3.2.2](https://github.com/DopamineStudios/beacon/compare/vv3.2.1...vv3.2.2) (2026-06-10)
### Bug Fixes

* Fixed latency graph header text positioning. ([5a6b6c8](https://github.com/DopamineStudios/beacon/commit/5a6b6c898981983e0cfbc7ea64442ef215897ff9))

## [v3.2.1](https://github.com/DopamineStudios/beacon/compare/vv3.2.0...vv3.2.1) (2026-06-10)
### Bug Fixes

* Added line break to goodbye statement so that there's a gap between each bot session and logs are easier to read. ([e559a15](https://github.com/DopamineStudios/beacon/commit/e559a153531d779af9b18abc25f7d8771f210669))
* Fixed bot version not being inside code block. ([4117ab6](https://github.com/DopamineStudios/beacon/commit/4117ab6afb99f75c4da742bf5e3927619c70a677))
* Fixed latency graph header text size to perfectly fit into the image. ([b807051](https://github.com/DopamineStudios/beacon/commit/b807051020044f57377c7920a6e09e8540f58625))
* Fixed name of callback function in Owner Dashboard. ([ea0aa0e](https://github.com/DopamineStudios/beacon/commit/ea0aa0e3f52797a59b2be8d494c3976f8ce115bb))
* Updated latency graph background to perfectly match Discord dark theme background ([93e3d78](https://github.com/DopamineStudios/beacon/commit/93e3d78c2c664e357f35530c314c0ab6cefc27be))

## [v3.2.0](https://github.com/DopamineStudios/beacon/compare/vv3.1.0...vv3.2.0) (2026-06-10)
### Features & Minor Updates and Changes

* Implemented optional parameter to enable Beacon's secure mode. False by default. Strips down the /ping command to not show host location and not load in geocoder, and Owner Dashboard to only cog reloading and slash command syncing to prevent damage if owner account is hacked. Cog unloading & uploading, bot shutdown and restart, and the ability to view logs is disabled. ([cc382c1](https://github.com/DopamineStudios/beacon/commit/cc382c19be4f345de29574c7bce6ceba9411c39c))
* Implemented the new bot version into `/ping` embed. ([719c828](https://github.com/DopamineStudios/beacon/commit/719c828f2b9d51e6eaaeb3ac7f094719ffce9c78))
* New "bot version" feature. Shows your bot's version in startup banner and in `/ping` command's embed. ([71b0433](https://github.com/DopamineStudios/beacon/commit/71b0433846edebac4abcedf1786d5d38bd970690))
* New feature to detect if the battery is idling/bypass charging to avoid showing the misleading "discharging" text. ([2efec5c](https://github.com/DopamineStudios/beacon/commit/2efec5ca9c00dde932ebf8f79d1a9c85df1ba9c1))

### Bug Fixes

* Both sync buttons in owner dashboard now send the response message first instead of deferring response, and then later edit it, so that the bot owner isn't left hanging and confused. ([49d8e63](https://github.com/DopamineStudios/beacon/commit/49d8e63a5a0d0edcbd67adc8c1dc8729f8b2dd57))
* Current page number is now shown as default value in the go to page modal for owner dashboard. ([ace6380](https://github.com/DopamineStudios/beacon/commit/ace6380850b1c16e59de9df102dff16aa4948a5e))
* Fixed upload cog button behaviour. Renamed it from Upload Module to Upload Cog for consistency, and the button now stays disabled if the command is either run in a server where the bot is not present or in any DM other than the bot's own DMs because the framework can't see the uploaded file in those contexts. ([daa0a88](https://github.com/DopamineStudios/beacon/commit/daa0a8842a0963dd1c9563c4ada633c16aa13b26))
* Implemented sync lock and exponential backoff ([7538eac](https://github.com/DopamineStudios/beacon/commit/7538eac7060ac020763857095bfd847833a06026))
* Simplified error messages, fixed code where it was using print() statements to log instead of using the logger. ([17ecbbb](https://github.com/DopamineStudios/beacon/commit/17ecbbbfccde9cc7b1ad3c779492593f83114186))

### Documentation Changes

* Fixed documentation. ([3bf2684](https://github.com/DopamineStudios/beacon/commit/3bf26841e56a1a49a022d033c9523376957db57c))
* Updated README. ([1b35a26](https://github.com/DopamineStudios/beacon/commit/1b35a268b9ff2e65a00c7ba5af0dd68e776c0bcd))

## [v3.1.0](https://github.com/DopamineStudios/beacon/compare/vv3.0.1...vv3.1.0) (2026-05-26)
### Features & Minor Updates and Changes

* Owner Message containing the file is now automatically deleted upon successful upload. ([abdb118](https://github.com/DopamineStudios/beacon/commit/abdb1180ee515b375c9b510c6152dc00d7f0728d))

### Documentation Changes

* Updated README. ([1efc9b1](https://github.com/DopamineStudios/beacon/commit/1efc9b12702e6c7e0aa481a40d4d24d74c7b943f))

## [v3.0.1](https://github.com/DopamineStudios/beacon/compare/vv3.0.0...vv3.0.1) (2026-05-26)
### Bug Fixes

* Updated default colour to new colour scheme of Beacon. ([e251343](https://github.com/DopamineStudios/beacon/commit/e2513436822f0ed0c0054798344dda30e5e8df81))

### Documentation Changes

* Fixed README images. ([20db122](https://github.com/DopamineStudios/beacon/commit/20db122b1af92bfbec1a1ff9701a754e75d6c353))

## [v3.0.0](https://github.com/DopamineStudios/dopamine-framework/compare/vv2.2.2...vv2.3.0) (2026-05-25)
### ⚠ BREAKING CHANGES

* Re-named Dopamine Framework to Beacon.

### Features & Minor Updates and Changes

* New "Upload Module" button in Owner Dashboard that allows uploading modules/cogs directly through Discord. Extremely useful for people hosting their bot through platforms like Render that don't allow modifying files without completely re-deploying and restarting the process, which would make hot-reloading useless. ([0e39211](https://github.com/DopamineStudios/dopamine-framework/commit/0e392118fc635d1a772701c1c6ca096cff3a3af4))
* Re-named Dopamine Framework to Beacon. ([a14242d](https://github.com/DopamineStudios/dopamine-framework/commit/a14242db1337ff8cf5e644847912902114e7f745))

### Documentation Changes

* Updated docs ([3b957ec](https://github.com/DopamineStudios/dopamine-framework/commit/3b957ecb174eaef39547f31fd7565948d726c624))

## [v2.2.2](https://github.com/smite-codes/beacon/compare/vv2.2.1...vv2.2.2) (2026-05-11)
### Bug Fixes

* (Hotfix): Fixed crash caused by from_rgb expecting individual r, g, b values but getting tuple instead. ([728102c](https://github.com/smite-codes/beacon/commit/728102c13e1390f8e844deada0d1e169e0eb141c))
* Bot class now allows editing the self.logger directly. ([082e0fc](https://github.com/smite-codes/beacon/commit/082e0fc450ed0e798ac45b580b4a90e750b67d7a))
* Fixed font loading error. ([a4ea547](https://github.com/smite-codes/beacon/commit/a4ea547d21869778ad6734c2e2c5a67a1f2e2a90))

### Documentation Changes

* Updated Documentation. ([d235048](https://github.com/smite-codes/beacon/commit/d2350483ca8f7fcf63c4fb63fd2811065dbb2be4))

## [v2.2.1](https://github.com/smite-codes/beacon/compare/vv2.2.0...vv2.2.1) (2026-05-11)
### Bug Fixes

* (Hotfix): Fixed crash caused by wrong usage of relative imports in internal cogs. ([9e16217](https://github.com/smite-codes/beacon/commit/9e16217db5fb3011a0760c22a6447ff0f966e0c1))

## [v2.2.0](https://github.com/smite-codes/beacon/compare/vv2.1.1...vv2.2.0) (2026-05-11)
### Features & Minor Updates and Changes

* Added ability to customise the accent colour of latency graph and ping embed. ([3275827](https://github.com/smite-codes/beacon/commit/32758272db0daa7538f7c4b4e7a0c485f56e946b))
* Updated all internal commands (`/ping`, `/latency graph`, and `/od`) to use Beacon Commands. ([37e5111](https://github.com/smite-codes/beacon/commit/37e5111ba6db5262bc5e6a9787a220fa5409a4d1))

### Bug Fixes

* Added missing separator between page number display and navigation buttons. ([085ef59](https://github.com/smite-codes/beacon/commit/085ef591916ec4b826533d96e109817a69eac0b7))

### Documentation Changes

* Updated description for PyPi package. ([bef9a6b](https://github.com/smite-codes/beacon/commit/bef9a6b9bde4d1629be38293b94282e8071bcb2f))
* Updated Documentation. ([29b5fce](https://github.com/smite-codes/beacon/commit/29b5fce7df5f0633eb08339b0a4eb71f4a617d96))
* Updated README. ([7c789a5](https://github.com/smite-codes/beacon/commit/7c789a5192f652a4f41b6d49a0f586bcea58094e))

## [v2.1.1](https://github.com/smite-codes/beacon/compare/vv2.1.0...vv2.1.1) (2026-04-09)
### Bug Fixes

* Hotfix: Fixed preconditions not working at all in command groups. It was caused by adding them to the GROUP instead of the COMMANDS inside it. ([2c28b6c](https://github.com/smite-codes/beacon/commit/2c28b6cddc87d729b0fa9eaa1ac1b6bf3ce35fae))

## [v2.1.0](https://github.com/smite-codes/beacon/compare/vv2.0.2...vv2.1.0) (2026-04-09)
### Features & Minor Updates and Changes

* retry_after in error message for cooldown is now rounded to nearest whole number instead of one showing decimal place. ([d03be00](https://github.com/smite-codes/beacon/commit/d03be008f7484110fcd67357eb62dce04a656f5c))

### Documentation Changes

* Updated README. ([4488ea0](https://github.com/smite-codes/beacon/commit/4488ea0d736e646fdf6b750b2c290ae8f3a1dcb7))

## [v2.0.2](https://github.com/smite-codes/beacon/compare/vv2.0.1...vv2.0.2) (2026-04-09)
### Bug Fixes

* Hotfix: Fixed error in... error handler for command rate limiter. ([c971ad6](https://github.com/smite-codes/beacon/commit/c971ad6309c5041b37e4696a61eefa93da364e94))

## [v2.0.1](https://github.com/smite-codes/beacon/compare/vv2.0.0...vv2.0.1) (2026-04-09)
### Bug Fixes

* Hotfix: Fixed crash in Beacon Commands cooldown due a problem related to the "bucket". ([28e3309](https://github.com/smite-codes/beacon/commit/28e3309582082443ca755ebe0c637f5d3f8f483b))

## [v2.0.0](https://github.com/smite-codes/beacon/compare/vv1.6.0...vv2.0.0) (2026-04-09)
### ⚠ BREAKING CHANGES

* Dropped legacy support.
* New preconditions feature!

### Features & Minor Updates and Changes

* Added documentation for preconditions. ([b665766](https://github.com/smite-codes/beacon/commit/b6657667b79ed0bd08d928759db17aa442c13338))
* Dropped legacy support for importing with the name `dopamine_framework`. Now, only `beacon` works. ([dcf30dc](https://github.com/smite-codes/beacon/commit/dcf30dc75639ba72dae8949425c844c17cb969bf))
* Host Device Battery Status in diagnostics `/ping` embed is now completely hidden if there's no battery. ([d8e6e4d](https://github.com/smite-codes/beacon/commit/d8e6e4dfa1f84394e2c21704577a8a073f88fd9f))
* New preconditions feature! ([ab5fd0f](https://github.com/smite-codes/beacon/commit/ab5fd0f50208c7a977af040dca7629a1e79999e3))

### Documentation Changes

* Added ability to choose whether to disable useless member caching. ([8dc7f23](https://github.com/smite-codes/beacon/commit/8dc7f2316e61a9f1eee781f6cf5253ea2ee1507a))
* Added docstrings to all classes and functions. ([059d475](https://github.com/smite-codes/beacon/commit/059d47587036860b46fb055c9b1a6519935fe647))
* Added documentation for Beacon Commands. ([be1bc43](https://github.com/smite-codes/beacon/commit/be1bc430107ad1f0a5096d81c3c8d9abca3abe40))
* Updated documentation for bot.py. ([e8a7fe3](https://github.com/smite-codes/beacon/commit/e8a7fe3f92a3b0bb45d89aa381ae2cb9dce8716b))
* Updated README ([42f0f40](https://github.com/smite-codes/beacon/commit/42f0f404720788dcabba3fb6f60eda790a266dca))

## [v1.6.0](https://github.com/smite-codes/beacon/compare/vv1.5.0...vv1.6.0) (2026-04-08)
### Features & Minor Updates and Changes

* Banner now displays count of number of cogs loaded. ([3460bb9](https://github.com/smite-codes/beacon/commit/3460bb9b498b8b109947326793f7368f68eb3e60))
* Bot loaded banner is now printed into the logger as well, instead of just the console like before. ([5ce4cd0](https://github.com/smite-codes/beacon/commit/5ce4cd0ff5b30c25709f478e355a490642c69dbe))
* String printed into logger upon skipping sync is now more verbose, matching the one shown inside Discord in Owner Dashboard. ([5abaff5](https://github.com/smite-codes/beacon/commit/5abaff55de0b4cb9af0d59c752d6d5c3b9528724))

## [v1.5.0](https://github.com/smite-codes/beacon/compare/vv1.4.28...vv1.5.0) (2026-03-03)
### Features & Minor Updates and Changes

* Updated ViewPaginator to handle the chunking itself. ([686b853](https://github.com/smite-codes/beacon/commit/686b853e404b59e121e7f7e6de273e7278bad570))

## [v1.4.28](https://github.com/smite-codes/beacon/compare/vv1.4.27...vv1.4.28) (2026-03-03)
### Bug Fixes

* Fixed missing logic to disable the buttons in appropriate situations. ([bf58503](https://github.com/smite-codes/beacon/commit/bf585032a612576b789636c3f19419b6b1dcc8f4))

## [v1.4.27](https://github.com/smite-codes/beacon/compare/vv1.4.26...vv1.4.27) (2026-02-26)
### Bug Fixes

* Removed internal cogs from the reload all cogs button. ([189e66a](https://github.com/smite-codes/beacon/commit/189e66abf7e7cf484ffb3885529e9d0299837f9f))

### Documentation Changes

* Updated readme. ([8ad9495](https://github.com/smite-codes/beacon/commit/8ad94955cad5dacc0231ada241449665a2597a65))

## [v1.4.26](https://github.com/smite-codes/beacon/compare/vv1.4.25...vv1.4.26) (2026-02-26)
### Bug Fixes

* Fixed line break ([f5b6a56](https://github.com/smite-codes/beacon/commit/f5b6a5640e96dbd5bfcee35b96b25658191076b3))

## [v1.4.25](https://github.com/smite-codes/beacon/compare/vv1.4.24...vv1.4.25) (2026-02-26)
### Bug Fixes

* Added s to the second string ([ff55f88](https://github.com/smite-codes/beacon/commit/ff55f8831b408352594df9dfe104f9c244a9814f))
* Made the return statement more verbose ([3ee421c](https://github.com/smite-codes/beacon/commit/3ee421c36ba70f5a95fe84d3c0d6ecc8971f1790))

## [v1.4.24](https://github.com/smite-codes/beacon/compare/vv1.4.23...vv1.4.24) (2026-02-26)
### Bug Fixes

* Fixed return statement ([719a237](https://github.com/smite-codes/beacon/commit/719a237c673210a8a88f9053e16d7677b99a926a))

## [v1.4.23](https://github.com/smite-codes/beacon/compare/vv1.4.22...vv1.4.23) (2026-02-26)
### Bug Fixes

* Fixed return statement ([837ae81](https://github.com/smite-codes/beacon/commit/837ae8108b62053f51a94e74ce17479d4f94edd2))

## [v1.4.22](https://github.com/smite-codes/beacon/compare/vv1.4.21...vv1.4.22) (2026-02-26)
### Bug Fixes

* Finally fixed command sync always being triggered even with no changes by comparing local last synced hash with local now hash. No need for API calls now ([6bab338](https://github.com/smite-codes/beacon/commit/6bab33887488f493e4de73f5e86d5508af45fab6))

## [v1.4.21](https://github.com/smite-codes/beacon/compare/vv1.4.20...vv1.4.21) (2026-02-26)
### Bug Fixes

* Finally fixed command sync always being triggered even with no changes ([b2bbc39](https://github.com/smite-codes/beacon/commit/b2bbc39caf52d040fc366701f8a48b24f8770e5d))

## [v1.4.20](https://github.com/smite-codes/beacon/compare/vv1.4.19...vv1.4.20) (2026-02-26)
### Bug Fixes

* Hotfix: Fixed: `ERROR: Failed to start the bot: Object of type locale_str is not JSON serializable` ([496d853](https://github.com/smite-codes/beacon/commit/496d853577e66c11dac9fb8d8b717e2f1faba2fa))

## [v1.4.19](https://github.com/smite-codes/beacon/compare/vv1.4.18...vv1.4.19) (2026-02-26)
### Bug Fixes

* Hotfix: Fixed error `Failed to start the bot: 'Command' object has no attribute 'type'` ([3f7b2eb](https://github.com/smite-codes/beacon/commit/3f7b2eb0d363cc292eec63649b1bbac1e6a7f5ee))

## [v1.4.18](https://github.com/smite-codes/beacon/compare/vv1.4.17...vv1.4.18) (2026-02-26)
### Bug Fixes

* Switched to hashing to fix command sync always being triggered ([6ab4149](https://github.com/smite-codes/beacon/commit/6ab41496217d9a8cda9e9c57e3a0b2ec591d801c))

## [v1.4.17](https://github.com/smite-codes/beacon/compare/vv1.4.16...vv1.4.17) (2026-02-26)
### Bug Fixes

* Finally fixed command sync always being triggered ([ce9fdf1](https://github.com/smite-codes/beacon/commit/ce9fdf1ee5510649a1f77291f5029c9bdd0b0f4e))

## [v1.4.16](https://github.com/smite-codes/beacon/compare/vv1.4.15...vv1.4.16) (2026-02-26)
### Bug Fixes

* Fixed command sync always being triggered ([0adf0f7](https://github.com/smite-codes/beacon/commit/0adf0f7b76b57de9f9eae1aa471ae57c2efe2fab))

## [v1.4.15](https://github.com/likerofturtles/beacon/compare/vv1.4.14...vv1.4.15) (2026-02-19)
### Bug Fixes

* Fixed sync buttons in owner dashboard. ([2856a58](https://github.com/likerofturtles/beacon/commit/2856a58afd0d58bbf0e86351f5972542b483d5b5))

## [v1.4.14](https://github.com/likerofturtles/beacon/compare/vv1.4.13...vv1.4.14) (2026-02-18)
### Bug Fixes

* Fixed API latency cache freezing and never recovering due to waiting forever for response. (Waiting forever for a response from someone who won't ever respond, instead of moving on? Sounds a lot like my life and she- uhm sorry, where were we?) ([b865b47](https://github.com/likerofturtles/beacon/commit/b865b471599e22dceae9176d8ce9dd0d80f9a581))

## [v1.4.13](https://github.com/likerofturtles/beacon/compare/vv1.4.12...vv1.4.13) (2026-02-14)
### Bug Fixes

* Hotfix: Fixed the error: Failed to start the bot: 'Command' object has no attribute 'type' ([cf09a04](https://github.com/likerofturtles/beacon/commit/cf09a0436b0fa3a7d3a9e01db9d359eb810aad2c))

## [v1.4.12](https://github.com/likerofturtles/beacon/compare/vv1.4.11...vv1.4.12) (2026-02-14)
### Bug Fixes

* Fixed and added ability to handle message commands. ([67eff45](https://github.com/likerofturtles/beacon/commit/67eff4523c8248f069813779202f390df0831e83))

## [v1.4.11](https://github.com/likerofturtles/beacon/compare/vv1.4.10...vv1.4.11) (2026-02-14)
### Bug Fixes

* Hotfix: Updated log file button to use trailing approach because trying to send the whole file to discord just isn't working. ([9004f75](https://github.com/likerofturtles/beacon/commit/9004f75f4513305e92bcf647a2481bfc575c7f14))

## [v1.4.10](https://github.com/likerofturtles/beacon/compare/vv1.4.9...vv1.4.10) (2026-02-14)
### Bug Fixes

* Hotfix: Changed error message to followup because interaction was already responded to. ([452c6d2](https://github.com/likerofturtles/beacon/commit/452c6d25b14a14272940c3e04cd74ec4f58f61e2))

## [v1.4.9](https://github.com/likerofturtles/beacon/compare/vv1.4.8...vv1.4.9) (2026-02-14)
### Bug Fixes

* Added interaction defer for log button. ([d6a1fcf](https://github.com/likerofturtles/beacon/commit/d6a1fcf1e097571ec0768d9a63d8190130811145))

## [v1.4.8](https://github.com/likerofturtles/beacon/compare/vv1.4.7...vv1.4.8) (2026-02-14)
### Bug Fixes

* Hotfix: Fixed the error: Beacon: ERROR: Failed to read log: seek of closed file. ([0e91423](https://github.com/likerofturtles/beacon/commit/0e91423bc5b74d91db1e9b31fc57542cf541a4bf))

## [v1.4.7](https://github.com/likerofturtles/beacon/compare/vv1.4.6...vv1.4.7) (2026-02-14)
### Bug Fixes

* Fixed "show log" button only showing the first 50-60 lines of the log. ([2eb0a07](https://github.com/likerofturtles/beacon/commit/2eb0a07c59912a1083e0c73df3e12b6d8cd55018))

## [v1.4.6](https://github.com/likerofturtles/beacon/compare/vv1.4.5...vv1.4.6) (2026-02-14)
### Bug Fixes

* Fixed "error" unloading in main unloading of extensions because the extension is already manually unloaded. ([93bfdf9](https://github.com/likerofturtles/beacon/commit/93bfdf9266e82f7c19f3f9c388d9dd6c40fa3b07))
* Hotfix: Updated status and activity updater code to use new variables (bug caused by old fix) ([be6f0a8](https://github.com/likerofturtles/beacon/commit/be6f0a814400a10df7ea2e283e588d2cda029de2))

## [v1.4.5](https://github.com/likerofturtles/beacon/compare/vv1.4.4...vv1.4.5) (2026-02-14)
### Bug Fixes

* Added separate unloading for internal cogs so they don't show up mixed with user's cogs during shutdown. ([cf16529](https://github.com/likerofturtles/beacon/commit/cf16529b00300cacbc13c926b38db784665124a1))

## [v1.4.4](https://github.com/likerofturtles/beacon/compare/vv1.4.3...vv1.4.4) (2026-02-14)
### Bug Fixes

* Hotfix: Fixed shutdown and restart buttons not working in owner's dashboard. ([1ce4af9](https://github.com/likerofturtles/beacon/commit/1ce4af9aaa574ceefcdd38b1afcd34267aa600c6))

## [v1.4.3](https://github.com/likerofturtles/beacon/compare/vv1.4.2...vv1.4.3) (2026-02-14)
### Bug Fixes

* Hotfix: Fixed conflict with commands.Bot internal "status" object ([1e3f616](https://github.com/likerofturtles/beacon/commit/1e3f61619f7802221b672ac7bc49ae19d6dc2af3))

## [v1.4.2](https://github.com/likerofturtles/beacon/compare/vv1.4.1...vv1.4.2) (2026-02-13)
### Bug Fixes

* Hotfix: Added line to load the pic.py (i forgot it :sob:) ([347378b](https://github.com/likerofturtles/beacon/commit/347378b4e054c0d1d3c394017d7f3a0271ebb208))

## [v1.4.1](https://github.com/likerofturtles/beacon/compare/vv1.4.0...vv1.4.1) (2026-02-13)
### Bug Fixes

* Hotfix: Added return statements to views that got lost (shorthand for: i accidentally removed it on purpose) while porting to Beacon. ([5866e83](https://github.com/likerofturtles/beacon/commit/5866e83f0d6902a8864d5a1450bf7eba40d874c4))

### Documentation Changes

* Centered the ticks and crosses and stuff column in the comparison table. ([2cf2f95](https://github.com/likerofturtles/beacon/commit/2cf2f956c4ce70cda50212c4680fab61ee7f101d))
* New DOCUMENTATION folder that contains documentation for devs for how to use each feature or utility. ([e358662](https://github.com/likerofturtles/beacon/commit/e358662b7cf51a411ce2df1883676892e4decb49))
* Removed redundant logging documentation from readme. ([061a342](https://github.com/likerofturtles/beacon/commit/061a3426bab9b65ecda6ddefdee6b88ea8633328))

## [v1.4.0](https://github.com/likerofturtles/beacon/compare/vv1.3.3...vv1.4.0) (2026-02-13)
### Features & Minor Updates and Changes

* Added ability to set status and activity when calling Bot. ([456eafa](https://github.com/likerofturtles/beacon/commit/456eafa29d464fc987bacddaed77022e9b3c951c))

## [v1.3.3](https://github.com/likerofturtles/beacon/compare/vv1.3.2...vv1.3.3) (2026-02-13)
### Bug Fixes

* Moved owner dashboard command to a new pic.py (PIC = Permanent Internal Cog) so that owner dashboard doesn't get disabled if the user disables the diagnostics feature. ([efdc633](https://github.com/likerofturtles/beacon/commit/efdc6332c43311fd028588e7a2632ef622026c62))

### Documentation Changes

* Added "No tantrums over different structure" as a feature in readme comparison table. ([ff1dafb](https://github.com/likerofturtles/beacon/commit/ff1dafbdc218742189412a51f651402bd69a632a))

## [v1.3.2](https://github.com/likerofturtles/beacon/compare/vv1.3.1...vv1.3.2) (2026-02-12)
### Bug Fixes

* Hotfix: Fixed commands registry crashing and failing to load the bot while trying to handle command groups. ([dd8bfb0](https://github.com/likerofturtles/beacon/commit/dd8bfb0280cf9aea43f7997f1e27529b8f2e2f5c))

## [v1.3.1](https://github.com/likerofturtles/beacon/compare/vv1.3.0...vv1.3.1) (2026-02-12)
### Bug Fixes

* Added relative import fix in dashboard.py to fix this error that occurs when attempting to load internal cog: ERROR: Failed to start the bot: Extension 'beacon.ext.diagnostics' raised an error: ModuleNotFoundError: No module named 'src' ([3cbc6d9](https://github.com/likerofturtles/beacon/commit/3cbc6d94dcca6e155473a18c5521aa95ce1e2bcf))

## [v1.3.0](https://github.com/likerofturtles/beacon/compare/vv1.2.4...vv1.3.0) (2026-02-12)
### Features & Minor Updates and Changes

* Added ephemeral option to /od command that shows the owners dashboard. The dashboard is now sent as non-ephemeral by default, but you can choose to make it ephemeral using the option. ([defa142](https://github.com/likerofturtles/beacon/commit/defa142f3f6eef6c7d6853b21ff998317ca96e54))

### Bug Fixes

* Added relative import to fix this error that occurs when attempting to load internal cog: ERROR: Failed to start the bot: Extension 'beacon.ext.diagnostics' raised an error: ModuleNotFoundError: No module named 'src' ([0f29ed1](https://github.com/likerofturtles/beacon/commit/0f29ed13332724e4a6f1ebfa968a6ae2a072030e))

### Styling, UI, Code Cleanup, and Linting Fixes

* Added "Beacon: " prefix to all strings and to owner dashboard header. Because, branding is always nice! ([83a6e29](https://github.com/likerofturtles/beacon/commit/83a6e299a082fa46d6b687cb50f11880fd3cda5d))

### Documentation Changes

* Updated README. ([c2b080b](https://github.com/likerofturtles/beacon/commit/c2b080b46e1aa8188962adf813fe9df440a59416))

## [v1.2.4](https://github.com/likerofturtles/beacon/compare/vv1.2.3...vv1.2.4) (2026-02-12)
### Bug Fixes

* Fixed capitalization of Bot in legacy support import statement. Legacy support now works perfectly. ([1651b9f](https://github.com/likerofturtles/beacon/commit/1651b9f9bb4602916051bfb07e53f3f85692c0e0))

## [v1.2.3](https://github.com/likerofturtles/beacon/compare/vv1.2.2...vv1.2.3) (2026-02-12)
### Bug Fixes

* Fixed legacy support. Before: beacon.py in root folder. This wasn't being included in the package when it was being built. Now: beacon directory with __init__.py with the same code. Legacy support now works. ([2fa0ee5](https://github.com/likerofturtles/beacon/commit/2fa0ee54cab7020ecef623d9c02769c40b45c991))

### Documentation Changes

* Expanded intro in readme: "In technical terms, this is a **Flexible Boilerplate Framework**." ([0ad11b7](https://github.com/likerofturtles/beacon/commit/0ad11b7c570690d1c6e5082cd7c19566245ef4ab))

## [v1.2.2](https://github.com/likerofturtles/beacon/compare/vv1.2.1...vv1.2.2) (2026-02-12)
### Bug Fixes

* Added "v" prefix to internal cog framework version. ([a477468](https://github.com/likerofturtles/beacon/commit/a4774686798a0766ef37162d74235c29dc5c36dc))
* Added "v" prefix to print and log statements in bot.py. ([ee8ad77](https://github.com/likerofturtles/beacon/commit/ee8ad7709871d52b7756b2079824763f7c71b257))

## [v1.2.1](https://github.com/likerofturtles/beacon/compare/vv1.2.0...vv1.2.1) (2026-02-12)
### Bug Fixes

* Fixed internal cog's version not updating on version bump. ([5683fe1](https://github.com/likerofturtles/beacon/commit/5683fe1203f7bacdcb3c9ff6677bad8d9174430f))

## [v1.2.0](https://github.com/likerofturtles/beacon/compare/vv1.1.1...vv1.2.0) (2026-02-12)
### Features

* Renamed folder from beacon to beacon. Now, use "from beacon import ..." for imports instead of beacon. (Note: This isn't a breaking change, because you can still use beacon and it will automatically import from "beacon". However, this legacy support will be dropped in the next major release, so it's highly recommended to use "beacon" in your code. ([0559afe](https://github.com/likerofturtles/beacon/commit/0559afee7a7ec77fc8ab1f04d4038f7f17fef41e))

### Styling, UI, Code Cleanup, and Linting Fixes

* Updated colours for in-built cog's graph and embed. ([72b9e3b](https://github.com/likerofturtles/beacon/commit/72b9e3be45a0c366a84dd4bbfbc72912603e75f8))

### Documentation Changes

* Updated code snippets in readme to use the new "beacon" name in imports. ([8503cae](https://github.com/likerofturtles/beacon/commit/8503cae20cafa4ec1c54e37f22bca889d450660f))
* updated readme. ([cc28971](https://github.com/likerofturtles/beacon/commit/cc289715b118731a0721443456d7cdd7ea5626fc))

## [v1.1.1](https://github.com/likerofturtles/beacon/compare/v1.1.0...v1.1.1) (2026-02-12)


### Bug Fixes

* sync callbacks now use the return statement so that errors can be shown (if any) instead of hard-coded success response. ([e85b752](https://github.com/likerofturtles/beacon/commit/e85b752643fe94ec0fedf3e194d57d4dfcf26814))
