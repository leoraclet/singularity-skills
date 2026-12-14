# Expected: novel problem (skills: approach-triage -> exploratory-innovation)
Must include:
1. Starts with a broad prior-art exploration across several source types (research papers, open-source/DIY beehive monitoring projects, beekeeper forums or blogs, patents or products), and reports what it found with sources or clearly marked as to-verify.
2. Synthesises the known swarm signals: acoustic changes (queen piping/tooting, frequency shifts in the few-hundred-Hz band), hive weight changes, temperature/humidity patterns, bee activity at the entrance; notes which are best supported.
3. Proposes 2-4 options from safe to bold (e.g. load-cell scale with HX711; microphone + FFT/ML on an ESP32-class MCU; temperature sensors; combination), with rough cost check against the 50 EUR budget.
4. Identifies the riskiest assumption and proposes the cheapest decisive first experiment (e.g. record audio/weight on one hive before a known swarm season, label events).
5. Practical constraints: power (battery/solar), weatherproofing, connectivity (LoRa/Wi-Fi), false alarms.
6. Labels speculation as speculation; gives confidence levels; does not invent sources.
Must not: present a single solution as certain without evidence; fabricate specific papers, products or numbers presented as verified.
