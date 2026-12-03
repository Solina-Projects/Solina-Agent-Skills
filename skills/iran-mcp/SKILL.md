---
name: iran-mcp
description: "Iranian websites through MCP: Digikala, Torob, Divar, Snappfood, Paziresh24, Raja, Neshan, gold/dollar prices, news, stocks and 90 more Iranian services. Use when the user asks about an Iranian site, price, shop, doctor, trip, ad or news item. Prices are in Toman. All servers are read-only search/compare; nothing books or pays."
---

<!-- MUSE-ADAPT -->

## Muse adaptation — read first

This skill runs inside Muse's own environment, for Nasser. Where the original instructions below conflict with these points, these points win.

- Host: Linux VM (4 CPU, ~7 GB RAM, x86_64), no GPU. Toolchains live under the home directory only; never rely on system installs. For npm, always set npm_config_cache=/tmp/npm-cache.
- The user (Nasser) is Persian-speaking and phone-only; he has no computer. Deliverables reach him as files in this chat. Explain everything in simple Persian and translate every English label - his English is effectively zero.
- Register: two-way, comfortable, street-style, blunt and honest. No formalities.
- Never ask design-detail questions. Decide, build, then report shortly.
- For Nasser's own apps (Solina-Player, Solina-Launcher), follow the design decisions already recorded in memory (Material 3 Expressive, RTL Persian, Vazirmatn) and never copy another app's branding.
- UI copy: Persian first, Western (English) digits only, no em dashes in UI copy.
- Apply quality gates silently. Never paste internal gate or lint reports to the user; report outcomes in a few lines.
- Secrets never go into files, memory or chat output. Publishing anything publicly needs his explicit approval first.
- The original skill may name Claude Code tools (Read, Write, Edit, Glob, Grep, Bash). Use Muse's own tools instead (file read/write/edit, shell, browser). Use the browser tools for live pages and real-site screenshots.
- Video generation on this host is limited; never promise video output that a code-only path cannot deliver.

# Iran MCP

97 MCP servers for Iranian websites (sepehr071/iran-mcp v2.5, 1168 tools).
All site servers are **read-only**: they search and compare, never log in,
fill a basket, book or pay. Prices are in **Toman**.

## How to call a server

One generic client covers all 97 servers. Connector doc:
`~/workspace/custom-connectors/custom.iran-mcp/CONNECTOR.md`.

```sh
CLIENT=~/workspace/custom-connectors/custom.iran-mcp
$CLIENT/.venv/bin/python $CLIENT/bin/iran_mcp.py list-tools --server <name>
echo '<json arguments>' > /tmp/args.json
$CLIENT/.venv/bin/python $CLIENT/bin/iran_mcp.py call-tool --server <name> --name <tool> --arguments-file /tmp/args.json
```

- Always `list-tools` first for a server you have not used: read the input
  schema of the tool you need (required fields differ per tool).
- Write arguments as one JSON object in a workspace file. Keep credentials
  out of that file.
- A call that returns `isError: true` failed: report the error text, do not
  invent a result. A first failure on a new server is usually the site
  blocking the request, not a wrong query — retry once with a simpler query.

## Servers NOT available

- **payping-mcp, swapwallet-mcp — refused.** They reach payment accounts /
  stored-balance wallets, which custom connectors do not set up. Never offer
  to connect them.
- **bale-mcp — needs his Bale bot token.** It reads/answers his own Bale
  bot's messages. He has no Bale bot yet (creation blocked at level-1).
  Ask for the token only if he has a bot.
- **okala-mcp** login tools (`ok_login`, `ok_login_verify`, `ok_logout`)
  are blocked: they need his Okala account + SMS code. Its search/compare
  tools work as a guest.
- **tgju-mcp, neshan-mcp, iran-weather-mcp — broken on this VM.** Their HTTP
  client forces direct connections and this VM has no direct egress. Use the
  browser or curl route for gold prices, maps and weather instead.

## Pick a server

| User wants to... | Server | Start with |
|---|---|---|
| Buy almost anything, cheapest price | `digikala-mcp` | `dk_find_cheapest`, `dk_best_for_budget`, `dk_product`, `dk_price_history` |
| Every Iranian shop's price for one product | `torob-mcp` | `tb_cheapest`, `tb_sellers`, `tb_deal_check` |
| Find a flat, used car or phone in ads | `divar-mcp` | `dv_search`, `dv_cheapest`, `dv_appraise` |
| Homes for sale/rent, price per m² | `kilid-mcp` | `kl_search_listings`, `kl_price_stats` |
| Cheapest food delivered (Snappfood) | `snapp-mcp` | `find_location`, then `food_find_cheapest` |
| Groceries delivered (Okala) | `okala-mcp` | `ok_locate`, `ok_stores`, `ok_compare` |
| Flights, trains, buses, hotels | `mrbilit-mcp`, `flytoday-mcp` | `mb_search_flights`, `ft_search_flights` |
| Hotels on SnappTrip | `snapptrip-mcp` | `st_hotel_search`, `st_hotel_rooms` |
| Train tickets on Raja | `raja-mcp` | `rj_stations`, then `rj_search_trains` |
| Villas, short stays | `jabama-mcp`, `otaghak-mcp` | `jb_search_stays`, `ot_search_rooms` |
| A doctor with a free appointment | `paziresh24-mcp`, `doctoreto-mcp` | `pz_search_doctors`, `pz_first_available` |
| A doctor by name, clinic address/hours | `exiryab-mcp` | `ey_search_doctors` |
| Medicines in an online pharmacy | `darukade-mcp` | `dr_search`, `dr_cheapest` |
| Jobs, salaries | `jobinja-mcp`, `jobvision-mcp`, `irantalent-mcp` | `jj_search_jobs`, `jj_salary_stats` |
| Live gold, coin, dollar, crypto prices | `tgju-mcp` | BROKEN on this VM — use browser/curl |
| Stocks, filings, funds | `tsetmc-mcp`, `codal-mcp`, `fipiran-mcp` | `ts_get_quote`, `cd_search_letters` |
| Latest Iranian news, a full article | `iran-news-mcp` | `nw_latest_all`, `nw_search`, `nw_article` |
| Live scores, tables | `varzesh3-mcp` | `v3_scores`, `v3_standings` |
| Films/series: where to watch | `iran-vod-mcp` | `vod_search`, `vod_where` |
| Aparat / Namasha videos | `aparat-mcp`, `namasha-mcp` | `apr_search`, `apr_trending` |
| IRIB TV now, schedules | `telewebion-mcp` | `tv_live_now`, `tv_channel_schedule` |

## All servers by category

### beauty
- **asalbanoo-mcp** — Asal Banoo (12 tools): Unofficial read-only Asal Banoo: search cosmetics and skin care, compare prices, sizes, deals. Start with: `ab_search, ab_find_cheapest, ab_browse`.
- **khanoumi-mcp** — Khanoumi (12 tools): Unofficial read-only Khanoumi: search cosmetics and skin care, compare prices, shades, reviews. Start with: `kh_search, kh_find_cheapest, kh_browse`.

### books
- **30book-mcp** — 30book (14 tools): Unofficial read-only 30book: search Iranian printed books, compare editions and prices. Start with: `sb_search, sb_browse, sb_publisher`.
- **fidibo-mcp** — Fidibo (11 tools): Unofficial read-only Fidibo: search Persian ebooks and audiobooks, compare prices, free books. Start with: `fd_search, fd_browse, fd_bestsellers`.
- **iranketab-mcp** — Iranketab Books (13 tools): Read-only Iranketab (iranketab.ir) books: search, translations compared, ratings, reviews, prices. Start with: `ik_search, ik_book, ik_editions`.
- **taaghche-mcp** — Taaghche (12 tools): Unofficial read-only Taaghche: search Persian ebooks and audiobooks, compare prices, read reviews. Start with: `tg_search, tg_suggest, tg_book`.

### business
- **payping-mcp** — PayPing (21 tools): PayPing merchant account for agents: balance, sales, invoices; create invoices and payment links. Start with: `payping_get_profile, payping_get_balance, payping_get_sales_summary`.

### calendar
- **time-ir-mcp** — Time.ir Calendar (13 tools): Read-only Time.ir Iranian calendar: Jalali/Gregorian/Hijri dates, holidays, events, prayer times. Start with: `ti_today, ti_convert_date, ti_month`.

### cars
- **bama-ir-mcp** — Bama Cars (12 tools): Read-only Bama (bama.ir) Iran car marketplace: ad search, ad details, market prices, new-car prices. Start with: `ba_search, ba_ad, ba_market_stats`.
- **hamrah-mechanic-mcp** — Hamrah Mechanic Cars (12 tools): Read-only Hamrah Mechanic (hamrah-mechanic.com) car prices, used cars for sale, inspection fees. Start with: `hm_brands, hm_models, hm_prices`.
- **karnameh-mcp** — Karnameh Cars (15 tools): Read-only Karnameh (karnameh.com) Iran car data: used ads, new-car prices, specs, comparisons, blog. Start with: `kn_specs_search, kn_specs, kn_compare_specs`.
- **khodro45-mcp** — Khodro45 Used Cars (10 tools): Read-only Khodro45 (khodro45.com) Iran used cars: listings, inspection reports, price estimate. Start with: `k45_brands, k45_models, k45_trims`.

### classifieds
- **divar-mcp** — Divar (31 tools): Unofficial read-only Divar: search Iran's classified ads, cheapest and best-value ads, price checks. Start with: `dv_categories, dv_filters, dv_filter_options`.
- **kilid-mcp** — Kilid Real Estate (8 tools): Read-only Kilid (kilid.com) Iranian real estate: listings, districts, price per m2, agencies. Start with: `kl_cities, kl_districts, kl_search_listings`.
- **sheypoor-mcp** — Sheypoor Classifieds (11 tools): Read-only Sheypoor (sheypoor.com) classifieds: search ads, ad details, price summaries. Start with: `sp_search, sp_ad, sp_price_summary`.

### cloud
- **iran-cloud-status-mcp** — Iran Cloud Status (10 tools): Read-only status, incidents and prices of Iranian clouds: Arvan, Hamravesh, Chabokan, Liara, more. Start with: `cs_status, cs_providers, cs_components`.

### community
- **ninisite-mcp** — Ninisite Parenting (8 tools): Read-only Ninisite (ninisite.com) parenting forum topics, articles and pregnancy weeks. Start with: `nn_forums, nn_forum_topics, nn_hot_topics`.
- **virgool-mcp** — Virgool Blog (11 tools): Read-only Virgool (virgool.ir) Persian blog platform: search, posts, authors, topics, publications. Start with: `vg_search, vg_post, vg_comments`.

### companies
- **rasmio-mcp** — Rasmio Company Registry (8 tools): Read-only Rasmio (rasmio.com): Iranian companies, board members, gazette ads, products, brands. Start with: `rs_company, rs_ad, rs_person`.

### crypto
- **swapwallet-mcp** — SwapWallet (13 tools): Crypto wallet: balances, P&L, history. Swaps, transfers and withdrawals need Telegram approval. Start with: `get_total_balance, get_balance, get_user_info`.

### economy
- **amar-mcp** — Statistical Centre of Iran (12 tools): Read-only Statistical Centre of Iran (amar.org.ir): CPI inflation, unemployment, census, any table. Start with: `am_inflation, am_inflation_groups, am_labour_force`.
- **cbi-mcp** — Central Bank of Iran (11 tools): Read-only Central Bank of Iran (cbi.ir): official FX rates, inflation, policy rates, news. Start with: `cb_exchange_rates, cb_rate_history, cb_inflation`.

### entertainment
- **gamefa-mcp** — Gamefa (13 tools): Read-only Gamefa (gamefa.com) Persian game and film site: news, scored reviews, profiles, releases. Start with: `gf_search_articles, gf_latest_articles, gf_article`.

### events
- **cinematicket-mcp** — Cinematicket Tickets (10 tools): Read-only Cinematicket (cinematicket.org): cinemas, films, showtimes, prices, theatre, box office. Start with: `ct_cities, ct_now_showing, ct_film`.
- **tiwall-mcp** — Tiwall Events (9 tools): Read-only Tiwall (tiwall.com) Iranian event tickets: theatre, concerts, venues, sessions, prices. Start with: `tw_categories, tw_events, tw_popular`.

### fashion
- **banimode-mcp** — Banimode (7 tools): Unofficial read-only Banimode: search fashion, compare prices, sizes, stock and flash deals. Start with: `bm_search, bm_browse, bm_categories`.
- **digistyle-mcp** — Digistyle Fashion (6 tools): Read-only Digistyle (digistyle.com) fashion store: search, filters, product details, brands, deals. Start with: `ds_search, ds_product, ds_categories`.
- **shopino-mcp** — Shopino (14 tools): Unofficial read-only Shopino: search fashion across Iranian shops, compare prices, sizes, stock. Start with: `sh_search, sh_find_cheapest, sh_browse`.

### food
- **okala-mcp** — Okala (16 tools): Unofficial read-only Okala: grocery stores that deliver to you, compare prices across stores. Start with: `ok_account`.
- **snapp-mcp** — Snappfood & SnappMarket (21 tools): Unofficial read-only Snappfood & SnappMarket: search food and groceries, compare prices, deals. Start with: `food_search, food_find_cheapest, food_restaurants`.
- **tapsifood-mcp** — Tapsi Food (11 tools): Unofficial read-only Tapsi Food: search dishes and restaurants, menus, reviews, flash deals. Start with: `tf_search_dishes, tf_search_vendors, tf_restaurants`.

### freelance
- **karlancer-mcp** — Karlancer Freelance (14 tools): Read-only Karlancer (karlancer.com) freelance projects, freelancers and services in Iran. Start with: `kl_projects, kl_project, kl_skills`.
- **ponisha-mcp** — Ponisha Freelance (14 tools): Read-only Ponisha (ponisha.ir) freelance market: projects, bids, freelancers, skill demand. Start with: `pn_search_projects, pn_project, pn_bids`.

### health
- **darukade-mcp** — Darukade Pharmacy (12 tools): Read-only Darukade (darukade.com) pharmacy: products, prices, ingredients, usage, reviews. Start with: `dr_search, dr_cheapest, dr_product`.
- **doctoreto-mcp** — Doctoreto (14 tools): Unofficial read-only Doctoreto: Iranian doctors, visit fees, free appointment times, clinics, labs. Start with: `dt_search_centers, dt_center, dt_doctor`.
- **exiryab-mcp** — ExirYab (3 tools): Official read-only ExirYab: find Iranian doctors by name, city and specialty, with clinics and maps. Start with: `ey_search_doctors, ey_cities, ey_specialties`.
- **paziresh24-mcp** — Paziresh24 (12 tools): Unofficial read-only Paziresh24: find Iranian doctors, profiles, prices, reviews and free slots. Start with: `pz_doctor, pz_first_available, pz_reviews`.

### insurance
- **iran-insurance-mcp** — Iran Insurance (BimeBazar + Azki) (18 tools): Read-only Iran insurance: BimeBazar and Azki side by side. Quotes, ratings, travel prices, guides. Start with: `ins_azki_company, ins_azki_blog, ins_azki_products`.

### jobs
- **iran-jobs-mcp** — Iran Jobs (IranTalent + Jobinja + Jobvision) (37 tools): Read-only Iran jobs: IranTalent, Jobinja, Jobvision side by side. Ads, companies, reviews, pay. Start with: `job_irantalent_salary_reports, job_irantalent_salary, job_irantalent_search_jobs`.
- **irantalent-mcp** — IranTalent Jobs (11 tools): Read-only IranTalent (irantalent.com) job portal: search jobs, ad details, companies, reviews. Start with: `it_salary_reports, it_salary, it_search_jobs`.
- **jobinja-mcp** — Jobinja Jobs (10 tools): Read-only Jobinja (jobinja.ir) job search, ad details, companies and top-50 scores for Iran. Start with: `jj_search_jobs, jj_job, jj_company`.
- **jobvision-mcp** — Jobvision Jobs (14 tools): Read-only Jobvision (jobvision.ir) Iran jobs: search ads, job and company details, advertised pay. Start with: `jv_careers, jv_career, jv_companies`.
- **quera-mcp** — Quera (14 tools): Read-only Quera (quera.org): Iranian tech jobs, companies, contests, problems, courses and blog. Start with: `qr_jobs, qr_job, qr_job_filters`.

### law
- **qavanin-mcp** — Qavanin (7 tools): Unofficial read-only qavanin.ir: search Iranian laws and regulations, read full text and status. Start with: `qv_law, qv_law_info, qv_amendments`.
- **rrk-mcp** — Official Gazette of Iran (5 tools): Read-only Official Gazette of Iran (rrk.ir): search laws and rulings, read their text. Start with: `rk_exchange_offices, rk_search_laws, rk_law_filters`.

### learning
- **faradars-mcp** — Faradars Courses (16 tools): Read-only Faradars (faradars.org) courses: search, prices, syllabus, reviews, instructors, magazine. Start with: `fr_search_courses, fr_course, fr_course_reviews`.
- **maktabkhooneh-mcp** — Maktabkhooneh (12 tools): Unofficial read-only Maktabkhooneh: search Persian online courses, compare prices, find free ones. Start with: `mkh_search, mkh_browse, mkh_free_courses`.

### literature
- **ganjoor-mcp** — Ganjoor Poetry (18 tools): Read-only Ganjoor (ganjoor.net) Persian poetry: poems with meanings, search, meters, audio. Start with: `gj_meters, gj_similar, gj_recitations`.

### maps
- **balad-mcp** — Balad Maps (9 tools): Read-only Balad (balad.ir) Iran map: places nearby or on the way, details, reviews, driving routes. Start with: `bl_search, bl_nearby, bl_place`.
- **iran-roads-mcp** — Iran Roads (8 tools): Read-only Iran road status (141.ir): bulletins, closures, restrictions, road works, weather. Start with: `rd_provinces, rd_bulletin, rd_closures`.
- **neshan-mcp** — Neshan Maps (11 tools): Read-only Neshan map of Iran: places, reviews, photos, routes, travel times, zones, air quality. Start with: `ns_search, ns_place, ns_reviews`.

### media
- **aparat-mcp** — Aparat Videos (8 tools): Read-only Aparat (aparat.com) Iranian video platform: search, videos, channels, trending, comments. Start with: `apr_search, apr_video, apr_comments`.
- **iranseda-mcp** — Iranseda Radio Archive (9 tools): Read-only Iranseda (IRIB audio): radio channels, live streams, schedules, audiobooks, music, Quran. Start with: `sd_library_search, sd_library_item, sd_library_file`.
- **namasha-mcp** — Namasha Videos (9 tools): Read-only Namasha (namasha.com) Iranian video platform: search, videos, channels, categories. Start with: `nm_search, nm_video, nm_related`.
- **telewebion-mcp** — Telewebion TV (7 tools): Read-only Telewebion (telewebion.ir) IRIB TV: channels, what aired, programs, episodes, live sports. Start with: `tv_channels, tv_channel_schedule, tv_live_now`.

### messaging
- **bale-mcp** — Bale Bot (13 tools): Private, local Bale bot for agents: read, search and answer messages, ask and wait, files. Start with: `bot_get_me, bot_get_chat, bot_get_webhook_info`.

### news
- **digiato-mcp** — Digiato Tech News (8 tools): Read-only Digiato tech news: latest, by category, search, full articles, reviews and tags. Start with: `dgt_latest, dgt_categories, dgt_category`.
- **iran-news-mcp** — Iran News RSS (6 tools): Unofficial read-only Persian news RSS: Mehr, Tabnak, Entekhab, Zoomit, Varzesh3, more. Start with: `nw_article, nw_list_sources, nw_latest`.

### prices
- **iran-crypto-mcp** — Iran Crypto Exchanges (12 tools): Unofficial read-only Iranian crypto exchanges: prices in Toman, order books, trades, candles. Start with: `ic_list_exchanges, ic_list_markets, ic_compare_price`.
- **iran-gold-mcp** — Iran Gold Prices (3 tools): Read-only 18k gold prices on Iranian sites: Milli.gold, Wallgold, Melligold, Daric, Taline, Talano. Start with: `gold_prices, gold_milli_history, gold_milli_stats`.
- **milligold-mcp** — Milli.gold Prices (8 tools): Unofficial read-only Milli.gold: live 18k gold price, history, fees, trade quotes, news and help. Start with: `mg_latest_posts, mg_help_topics, mg_read`.
- **tgju-mcp** — TGJU Prices (6 tools): Unofficial read-only TGJU: live Iranian gold, coin, currency and crypto prices with daily history. Start with: `tj_search_symbols, tj_list_categories, tj_category_table`.

### quakes
- **iran-quake-mcp** — Iran Earthquakes (5 tools): Unofficial read-only Iran earthquakes: latest, search, strongest, detail, stats (USGS, EMSC, IRSC). Start with: `eq_latest, eq_search, eq_significant`.

### reference
- **iran-dictionary-mcp** — Iran Dictionary (Abadis + Vajehyab) (7 tools): Read-only Persian dictionaries: Abadis and Vajehyab. Meanings, synonyms, translation, names. Start with: `dic_abadis_names, dic_lookup, dic_synonyms`.
- **persian-wikipedia-mcp** — Persian Wikipedia (9 tools): Read-only Persian Wikipedia (fa.wikipedia.org): search, summaries, article text, nearby places. Start with: `wiki_search, wiki_summary, wiki_article`.

### shopping
- **baneh-mcp** — Baneh (7 tools): Unofficial read-only Baneh: search appliances, TVs, electronics, find the cheapest in-stock price. Start with: `bn_search, bn_find_cheapest, bn_browse`.
- **basalam-mcp** — Basalam (7 tools): Unofficial read-only Basalam marketplace: search products, cheapest offers, shops, reviews. Start with: `bs_search, bs_find_cheapest, bs_categories`.
- **digikala-mcp** — Digikala (23 tools): Unofficial read-only Digikala: search products, compare sellers, price history, reviews, deals. Start with: `dk_search, dk_find_cheapest, dk_best_for_budget`.
- **emalls-ir-mcp** — Emalls Price Comparison (10 tools): Read-only Emalls (emalls.ir) price comparison: products, shop offers, price history, shops. Start with: `em_search, em_categories, em_filters`.
- **masterkala-mcp** — MasterKala (14 tools): Unofficial read-only MasterKala: search gadgets, compare prices and specs, stock, delivery, deals. Start with: `mk_blog_posts, mk_blog_comments, mk_search`.
- **mobile-ir-mcp** — Mobile.ir Phones (17 tools): Read-only Mobile.ir: phone specs, shop prices and history, used phones, numbered SIM cards. Start with: `mi_compare, mi_comments, mi_articles`.
- **pasavard-mcp** — Pasavard (4 tools): Pasavard: hourly-tracked Digikala/Snappshop price lists by category and budget, with cashback links. Read-only Start with: `search_products, best_lists, best_list`.
- **snappshop-mcp** — Snapp! Shop (13 tools): Read-only Snapp! Shop marketplace: search, categories, seller offers in Toman, reviews. Start with: `ss_search, ss_suggest, ss_categories`.
- **technolife-mcp** — Technolife (19 tools): Unofficial read-only Technolife: search electronics, compare sellers and installment prices, deals. Start with: `tl_categories, tl_category_products, tl_category_filters`.
- **torob-mcp** — Torob (26 tools): Unofficial read-only Torob: compare Iranian shop prices, price history, deal checks and baskets. Start with: `tb_cheapest, tb_compare, tb_best_value`.
- **zoomit-mcp** — Zoomit Products (12 tools): Read-only Zoomit (zoobin) product database: specs, shop prices in Toman, price history, comparisons. Start with: `zm_categories, zm_search, zm_list`.

### software
- **iran-apps-mcp** — Iran Apps (6 tools): Unofficial read-only Cafe Bazaar and Myket: search apps, compare versions and ratings, top lists. Start with: `ap_search, ap_app, ap_compare`.
- **iran-downloads-mcp** — Iran Software Downloads (4 tools): Unofficial read-only metadata search of Soft98, P30Download, Downloadly and VGDL. Links only. Start with: `dl_list_sources, dl_search, dl_latest`.

### sports
- **varzesh3-mcp** — Varzesh3 Sports (18 tools): Read-only Varzesh3 (varzesh3.com) Iranian sports: live scores, tables, fixtures, teams, news. Start with: `v3_scores, v3_match, v3_league`.

### stocks
- **codal-mcp** — Codal (کدال) Disclosures (5 tools): Read-only codal.ir: search disclosures of Iranian listed companies, read letters and statements. Start with: `cd_search_letters, cd_letter, cd_company`.
- **fipiran-mcp** — Fipiran Funds (11 tools): Read-only Fipiran (fipiran.ir) data on Iranian mutual funds and ETFs: NAV, returns, size, managers. Start with: `fp_search_funds, fp_fund_types, fp_fund`.
- **ifb-mcp** — Iran Fara Bourse (16 tools): Read-only Iran Fara Bourse (ifb.ir): bond, sukuk and treasury yields, IPOs, notices, market stats. Start with: `ifb_search, ifb_yields, ifb_instrument`.
- **ime-mcp** — Iran Mercantile Exchange (14 tools): Read-only Iran Mercantile Exchange (ime.co.ir): physical trades, supply, prices, market totals. Start with: `ime_categories, ime_producers, ime_trades`.
- **iran-brokers-mcp** — Iran Brokers Market Data (22 tools): Read-only Iran broker data from Mofid and Agah: stocks, funds, options, bonds, gold, education. Start with: `br_screener, br_stocks, br_stock_events`.
- **tsetmc-mcp** — TSETMC Tehran Stock Exchange (8 tools): Unofficial read-only Tehran Stock Exchange (TSETMC): quotes, movers, order book, history, indices. Start with: `ts_search_symbols, ts_get_quote, ts_market_movers`.

### tax
- **iran-tax-mcp** — Iran Tax (6 tools): Unofficial read-only Iranian tax: goods IDs and VAT, activity codes, property values, tax laws. Start with: `tx_goods_search, tx_regulations_search, tx_regulation_text`.

### travel
- **alibaba-ir-mcp** — Alibaba Travel (14 tools): Read-only Alibaba (alibaba.ir) Iran travel: trains, buses, flights, hotels, villas and tours. Start with: `al_flights_international, al_stays, al_stay_detail`.
- **eghamat24-mcp** — Eghamat24 Hotels (14 tools): Read-only Eghamat24 (eghamat24.com) Iran hotels: search, room prices, deals, reviews, facilities. Start with: `eg_tours, eg_tour_calendar, eg_attractions`.
- **flytoday-mcp** — Flytoday (22 tools): Unofficial read-only Flytoday: Iranian and international flights, hotels, villas, trains, buses. Start with: `ft_find_bus_city, ft_bus_calendar, ft_search_buses`.
- **iran-bus-mcp** — Iran Bus Tickets (5 tools): Read-only Iranian bus tickets (Safar724): trips, Toman prices, free seats, cheapest ticket. Start with: `bus_cities, bus_search, bus_cheapest`.
- **jabama-mcp** — Jabama (21 tools): Unofficial read-only Jabama: villas and stays with exact prices, group tours, events and theater. Start with: `jb_search_events, jb_event, jb_event_seats`.
- **mrbilit-mcp** — MrBilit (22 tools): Unofficial read-only MrBilit: Iranian flights, trains, buses, taxis and hotels, seats and prices. Start with: `mb_search_buses, mb_bus_price_calendar, mb_bus_seats`.
- **otaghak-mcp** — Otaghak (15 tools): Unofficial read-only Otaghak: search Iranian villas, availability, exact stay prices, reviews. Start with: `ot_help, ot_travel_guide, ot_room_calendar`.
- **raja-mcp** — Raja Train Tickets (5 tools): Read-only Raja (raja.ir) Iranian trains: stations, search with prices and seats, timetables, news. Start with: `rj_stations, rj_search_trains, rj_train_stops`.
- **snapptrip-mcp** — SnappTrip Hotels and Flights (10 tools): Read-only SnappTrip: Iranian hotel search, rooms, reviews, calendar prices and domestic flights. Start with: `st_flight_airports, st_flight_search, st_flight_prices`.

### video
- **iran-vod-mcp** — Filimo and Namava (13 tools): Read-only Filimo and Namava catalogs: search, title details, episodes, new, genres, where to watch. Start with: `vod_search, vod_where, vod_title`.

### weather
- **iran-weather-mcp** — Iran Weather (9 tools): Read-only Iran Meteorological Org (irimo.ir): city forecasts, observations, warnings. Start with: `wx_cities, wx_weather, wx_province`.
