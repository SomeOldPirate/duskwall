import json
L = {}
def put(path, value):
    d = L
    parts = path.split('.')
    for p in parts[:-1]: d = d.setdefault(p, {})
    d[parts[-1]] = value
def group(prefix, mapping):
    for k, v in mapping.items(): put(f'{prefix}.{k}', v)

put('TYPES.Actor.scoundrel', 'Scoundrel'); put('TYPES.Actor.crew', 'Crew'); put('TYPES.Actor.faction', 'Faction'); put('TYPES.Actor.clock', 'Clock')
group('TYPES.Item', {'playbook': 'Playbook', 'ability': 'Special Ability', 'gear': 'Item', 'crewType': 'Crew Type', 'crewAbility': 'Crew Ability', 'cohort': 'Cohort'})

group('DW.Attribute', {'insight': 'Insight', 'prowess': 'Prowess', 'resolve': 'Resolve'})
acts = {'hunt':'Hunt','study':'Study','survey':'Survey','tinker':'Tinker','finesse':'Finesse','prowl':'Prowl','skirmish':'Skirmish','wreck':'Wreck','attune':'Attune','command':'Command','consort':'Consort','sway':'Sway'}
group('DW.Action', acts)
group('DW.ActionHint', {
 'hunt': 'Hunt a target; gather information about its location and movements; attack with precision shooting from a distance.',
 'study': 'Study a person, document, or item with close scrutiny to gather information and apply knowledge; gain a deeper understanding; do research.',
 'survey': 'Survey a location or situation to understand what’s going on; sense trouble before it happens; gather information about opportunities or exploits.',
 'tinker': 'Tinker with mechanisms to create, modify, disable, or repair; disable a trap, pick a lock, or crack a safe.',
 'finesse': 'Finesse an item from someone’s pocket; employ subtle misdirection or sleight-of-hand; handle a vehicle or a mount.',
 'prowl': 'Prowl about unseen and traverse obstacles; climb, swim, run, jump, and tumble. Ambush with close violence.',
 'skirmish': 'Skirmish with an opponent in close combat; assault or hold a position; brawl and wrestle.',
 'wreck': 'Wreck a place, item, or obstacle with savage force or carefully applied sabotage; breach defenses with force; create distractions and chaos.',
 'attune': 'Attune to spirits and the ghost field; channel electroplasmic energy; perceive and communicate with ghosts; understand spectrology.',
 'command': 'Command obedience with your force of personality; intimidate or threaten; lead an action with one of the crew’s gangs.',
 'consort': 'Consort with connections from your heritage, background, friends, or rivals to gain access to resources, information, people, or places.',
 'sway': 'Sway someone with charm, logic, deception, disguise, or bluff; change attitudes or behavior with manipulation or seduction.'})
group('DW.Position', {'label': 'Position', 'controlled': 'Controlled', 'risky': 'Risky', 'desperate': 'Desperate',
 'controlledHint': 'You act on your terms. You exploit a dominant advantage.', 'riskyHint': 'You go head to head. You act under fire. You take a chance.',
 'desperateHint': 'You overreach your capabilities. You’re in serious trouble.'})
group('DW.Effect', {'label': 'Effect', 'zero': 'Zero', 'limited': 'Limited', 'standard': 'Standard', 'great': 'Great', 'extreme': 'Extreme'})
group('DW.Result', {'critical': 'Critical', 'success': 'Full success', 'partial': 'Partial success', 'failure': 'Bad outcome'})
put('DW.Outcome.critical', 'You do it with increased effect.')
put('DW.Outcome.criticalEffect', '')
put('DW.Outcome.success', 'You do it.')
group('DW.Outcome.controlled', {'partial': 'You hesitate. Withdraw and try a different approach, or else do it with a minor consequence: a minor complication occurs, you have reduced effect, you suffer lesser harm, you end up in a risky position.',
 'failure': 'You falter. Press on by seizing a risky opportunity, or withdraw and try a different approach.'})
group('DW.Outcome.risky', {'partial': 'You do it, but there’s a consequence: you suffer harm, a complication occurs, you have reduced effect, you end up in a desperate position.',
 'failure': 'Things go badly. You suffer harm, a complication occurs, you end up in a desperate position, you lose this opportunity.'})
group('DW.Outcome.desperate', {'partial': 'You do it, but there’s a consequence: you suffer severe harm, a serious complication occurs, you have reduced effect.',
 'failure': 'It’s the worst outcome. You suffer severe harm, a serious complication occurs, you lose this opportunity for action.'})
group('DW.Fortune', {'title': 'Fortune Roll', 'kicker': 'Fortune', 'trait': 'Trait', 'traitHint': 'Morale, toughness, quality, magnitude, Tier…',
 'dice': 'Dice', 'hint': 'Generally 1 to 4 dice, from the trait that applies. Zero dice rolls two and keeps the lowest.', 'secret': 'Roll in secret (GM only)',
 'critical': 'Exceptional result: the trait manifests with extreme effect.', 'success': 'Full effect: the trait manifests strongly.',
 'partial': 'Limited effect: the trait manifests partially.', 'failure': 'Poor result: the trait barely manifests at all.'})
group('DW.Plan', {'heading': 'Plan', 'detail': 'Detail', 'detailHint': 'The one detail the plan needs.',
 'assault': 'Assault', 'assaultDetail': 'Point of attack', 'deception': 'Deception', 'deceptionDetail': 'Method',
 'stealth': 'Stealth', 'stealthDetail': 'Entry point', 'occult': 'Occult', 'occultDetail': 'Arcane power',
 'social': 'Social', 'socialDetail': 'Connection', 'transport': 'Transport', 'transportDetail': 'Route'})
group('DW.Load', {'label': 'Load', 'light': 'Light', 'normal': 'Normal', 'heavy': 'Heavy',
 'lightHint': 'You look like an ordinary citizen. You’re faster and less conspicuous.',
 'normalHint': 'You look like a scoundrel, ready for trouble.',
 'heavyHint': 'You look like an operative on a dangerous mission. You’re slower.',
 'instructions': 'Choose your load when the score begins. During the score, tick items as you reveal you brought them.',
 'over': 'You’re carrying more than your load allows.'})
group('DW.Load.hull', {'light': 'Small', 'normal': 'Medium', 'heavy': 'Heavy'})
group('DW.Quality', {'documents': 'Documents', 'gear': 'Gear', 'implements': 'Implements', 'supplies': 'Supplies', 'tools': 'Tools', 'weapons': 'Weapons'})
group('DW.Cohort', {'label': 'Cohorts', 'gang': 'Gang', 'expert': 'Expert', 'vehicle': 'Vehicle', 'kind': 'Kind', 'types': 'Types (up to two)',
 'adepts': 'Adepts', 'rooks': 'Rooks', 'rovers': 'Rovers', 'skulks': 'Skulks', 'thugs': 'Thugs',
 'harm0': 'Unharmed', 'harm1': 'Weak', 'harm2': 'Impaired', 'harm3': 'Broken', 'harm4': 'Dead',
 'edges': 'Edges', 'flaws': 'Flaws', 'elite': 'Elite', 'hasArmor': 'Has armor', 'expertType': 'Expertise', 'expertHint': 'Doctor, Investigator, Occultist, Assassin…',
 'newGang': 'A gang of {type}', 'none': 'No cohorts yet. A new cohort costs two upgrades.',
 'quality': 'Quality {n}', 'qualityLabel': 'Quality', 'scaleLabel': 'Scale', 'eliteNote': '+1d: elite.', 'impairedNote': '-1d: impaired.',
 'rollHint': 'Send the cohort to act on its own: roll its quality.', 'brokenWarn': '{name} is broken and can’t act until they recover.',
 'derived': 'Quality {quality} from the crew’s Tier. Rolls {pool}d on its own.'})
for i in range(7):
    put(f'DW.Scale.{i}', ['1 or 2 people', 'Small gang (3-6)', 'Medium gang (12)', 'Large gang (20)', 'Huge gang (40)', 'Massive gang (80)', 'Colossal gang (160)'][i])
group('DW.Faction', {'underworld': 'Underworld', 'institutions': 'Institutions', 'labor': 'Labor & Trade', 'citizenry': 'Citizenry', 'fringe': 'The Fringe', 'other': 'Other',
 'category': 'Category', 'status': 'Status', 'turf': 'Turf', 'notables': 'Notable NPCs', 'assets': 'Assets', 'allies': 'Allies', 'enemies': 'Enemies',
 'situation': 'Situation', 'ledger': 'Factions of Doskvol', 'empty': 'There are no factions in this world yet.', 'import': 'Import the factions of Doskvol',
 'imported': 'Imported {n} factions.', 'folder': 'Factions of Doskvol', 'tierHoldStatus': 'Tier · Hold · Status', 'warWith': 'At war with'})
group('DW.Status', {'allies': 'Allies', 'friendly': 'Friendly', 'helpful': 'Helpful', 'neutral': 'Neutral', 'interfering': 'Interfering', 'hostile': 'Hostile', 'war': 'War'})
group('DW.Clock', {'progress': 'Progress', 'danger': 'Danger', 'racing': 'Racing', 'tugofwar': 'Tug-of-war', 'project': 'Long-term project', 'faction': 'Faction',
 'new': 'New clock', 'panel': 'Clocks', 'pinned': 'Show on the clocks panel', 'unpin': 'Take off the panel', 'size': 'Segments', 'kind': 'Kind', 'plural': 'Clocks',
 'noneHint': 'No clocks pinned. Create a clock, or pin one from its sheet.'})
group('DW.Payoff', {'title': 'Payoff for {name}', 'kicker': 'Payoff', 'ok': 'Take the payoff', 'button': 'Payoff & heat',
 'coin2': '2 coin: minor job; several full purses.', 'coin4': '4 coin: small job; a strongbox.', 'coin6': '6 coin: standard score; decent loot.',
 'coin8': '8 coin: big score; serious loot.', 'coin10': '10 coin: major score; impressive loot.', 'custom': 'Other amount:',
 'coinLegend': 'Coin', 'coinBonus': 'Claim bonus coin', 'coinBonusHint': 'Add +2 for a claim such as Fixer, Envoy or Loyal Fence if it applies.',
 'tithe': 'Pay a tithe (Tier+1 coin)', 'titheNote': 'Tithe paid: -{n} coin.', 'repLegend': 'Rep',
 'quiet': 'Kept completely quiet (no rep, no status changes)', 'noTraces': 'No Traces: half rep',
 'repFull': 'Your rep tracker is full: you earn no rep until you develop.', 'repFullNote': 'Rep tracker full: no rep earned.',
 'summary': '+{coin} coin · +{rep} rep · +{heat} heat', 'overflow': '{n} coin won’t fit in the vault and goes to the scoundrels’ stashes.',
 'distributed': 'Coin shared out to stashes', 'claimRep': '+{n} rep from claims.'})
group('DW.Heat', {'legend': 'Heat', 'base0': '0: smooth & quiet; low exposure.', 'base2': '2: contained; standard exposure.',
 'base4': '4: loud & chaotic; high exposure.', 'base6': '6: wild; devastating exposure.', 'profile': '+1: high-profile or well-connected target',
 'hostile': '+1: on hostile turf', 'war': '+1: at war', 'killing': '+2: killing was involved', 'extra': 'Other heat (complications, bargains)',
 'crowsVeil': 'Crow’s Veil: no extra heat for killing.', 'crowsVeilShort': 'Crow’s Veil negates', 'claims': 'Claims: {n} heat per score.',
 'wantedUp': 'Heat filled: wanted level rises to {n}.'})
group('DW.Entanglement', {'kicker': 'Entanglements', 'or': ' or ', 'subtitle': 'Heat {heat} · Wanted {wanted}', 'button': 'Roll entanglements'})
ent = {
 'arrest': ('Arrest', 'An Inspector presents a case file of evidence to a magistrate, to begin prosecution of your crew. The Bluecoats send a detail to arrest you. Pay them off with coin (wanted level +3 = {payoff}), hand someone over for arrest (this clears your heat), or try to evade capture.'),
 'cooperation': ('Cooperation', 'A +3 status faction asks you for a favor. Agree to do it or forfeit 1 rep per Tier of the friendly faction or lose 1 status with them. If you don’t have a +3 faction status, you avoid entanglements right now.'),
 'demonicNotice': ('Demonic Notice', 'A demon approaches the crew with a dark offer. Accept, hide until it loses interest (forfeit 3 rep), or deal with it another way.'),
 'flipped': ('Flipped', 'One of your contacts, patrons, clients, or a group of your customers switches allegiances due to the heat on you. They’re loyal to another faction now.'),
 'gangTrouble': ('Gang Trouble', 'One of your gangs (or other cohorts) causes trouble due to their flaw(s). Lose face (forfeit rep equal to your Tier+1 = {rep}), make an example of one of the gang members, or face reprisals from the wronged party. If you lack a gang or other cohort with a flaw, there’s no entanglement.'),
 'interrogation': ('Interrogation', 'The Bluecoats round up one of the PCs to question them about the crew’s crimes. How did they manage to capture you? Pay them off with 3 coin, or they beat you up (level 2 harm) and you tell them what they want to know (+3 heat). You can resist each of those consequences separately.'),
 'questioning': ('Questioning', 'The Bluecoats grab an NPC member of your crew or one of the crew’s contacts, to question them about your crimes. Who do the Bluecoats think is most vulnerable? Make a fortune roll to see how much they talk (1-3: +2 heat, 4/5: +1 heat), or pay the Bluecoats off with 2 coin.'),
 'reprisals': ('Reprisals', 'An enemy faction makes a move against you (or a friend, contact, or vice purveyor). Pay them (1 rep and 1 coin) per Tier of the enemy as an apology, allow them to mess with you or yours, or fight back and show them who’s boss.'),
 'rivals': ('Rivals', 'A neutral faction throws their weight around. They threaten you, a friend or contact, or one of your vice purveyors. Forfeit (1 rep or 1 coin) per Tier of the rival, or stand up to them and lose 1 status with them.'),
 'showOfForce': ('Show of Force', 'A faction with whom you have a negative status makes a play against your holdings. Give them 1 claim or go to war (drop to -3 status). If you have no claims, lose 1 hold instead.'),
 'unquietDead': ('Unquiet Dead', 'A rogue spirit is drawn to you (perhaps it’s a past victim?). Acquire the services of a Whisper or Rail Jack to attempt to destroy or banish it, or deal with it yourself.'),
 'usualSuspects': ('The Usual Suspects', 'The Bluecoats grab someone in the periphery of your crew. One player volunteers a friend or vice purveyor as the person most likely to be taken. Make a fortune roll to find out if they resist questioning (1-3: +2 heat, 4/5: level 2 harm), or pay the Bluecoats off with 1 coin.'),
}
for k, (n, tx) in ent.items():
    put(f'DW.Entanglement.{k}.name', n); put(f'DW.Entanglement.{k}.text', tx)
group('DW.Downtime', {'label': 'Downtime', 'kicker': 'Downtime', 'title': '{name}: {activity}',
 'acquire': 'Acquire Asset', 'project': 'Long-Term Project', 'recover': 'Recover', 'heat': 'Reduce Heat', 'train': 'Train', 'vice': 'Indulge Vice',
 'left': '{n} free left', 'what': 'What are you doing?', 'help': '+1d: a friend or contact helps',
 'acquireHint': 'A carriage, a gang of thugs for the night, a forged warrant…', 'projectHint': 'What are you working towards?',
 'recoverHint': 'Who treats you, and how?', 'heatHint': 'How do you reduce the heat on the crew?',
 'acquireClaim': '+1d: Warehouses', 'recoverClaim': '+1d: Infirmary (or similar claim)', 'heatClaim': '+1d: Hagfish Farm (after a killing)', 'projectClaim': '+1d',
 'acquireExplain': 'Roll the crew’s Tier ({n}). 1-3 inferior (Tier-1), 4/5 standard (Tier), 6 fine (Tier+1), critical exceptional (Tier+2).',
 'projectClock': 'Project clock', 'newProject': 'New project', 'newName': 'New project name',
 'bumpHint': 'After the roll you may spend coin to raise the result, one level per coin.',
 'tierRoll': 'Tier roll ({n}d)', 'acquireResult': 'You acquire an asset of quality {q}.',
 'projectResult': '{n} segments on {clock}.', 'recoverResult': '{n} ticks: healing clock {total}/{max}.',
 'recoverHealed': '{n} ticks: the healing clock fills. Each harm is reduced by one level.', 'heatResult': 'Heat reduced by {n}.',
 'bumped': 'raised with coin', 'noClockPermission': 'You can’t create actors: ask the GM to make the project clock. The ticks are reported on the card.', 'trainTitle': '{name} trains', 'trainOk': 'Train', 'trainWhich': 'Which track?',
 'trainBonus': '+1 from crew training', 'trainDone': 'already trained this downtime', 'trained': 'Trained: +{n} xp in {track}.',
 'extraTitle': 'An extra activity', 'extraExplain': 'You’ve used your free downtime activities. Each extra activity costs 1 coin or 1 rep.',
 'pay': 'Pay', 'payCoin': '1 coin (you have {n})', 'payRep': '1 crew rep (the crew has {n})', 'noCoin': 'Not enough coin.', 'noRep': 'Not enough rep.',
 'begin': 'Begin downtime', 'begins': 'Downtime begins', 'end': 'End downtime', 'armorBack': 'Every scoundrel recovers their armor.',
 'cohortsMend': 'Cohorts recover one level of harm.', 'activities': 'Each scoundrel has {n} free downtime activities.',
 'income': 'Income claims: {claims}.', 'crewHint': 'The GM opens downtime: armor resets, cohorts mend, and income claims pay out. Scoundrels take their activities from their own sheets.'})
group('DW.Income', {'title': 'Claim income', 'line': '{claim}: highest {top} - heat {heat} = {coin} coin', 'total': '+{n} coin to the crew'})
group('DW.Vice', {'title': '{name} indulges their vice', 'kicker': 'Indulge Vice', 'none': 'No vice chosen.',
 'explain': 'Roll your lowest attribute ({n}d) and clear stress equal to the highest die. You have {stress} {label}. Clear more than you have and you overindulge.',
 'cleared': 'Cleared {n} {label}', 'overindulged': 'Overindulged!', 'overindulgedHint': 'You make a bad call because of your vice. Choose one:',
 'attractTrouble': 'Attract Trouble', 'attractTroubleHint': 'Select or roll an additional entanglement.',
 'brag': 'Brag', 'bragHint': 'You brag about your exploits. +2 heat.', 'bragApplied': '+2 heat to the crew.',
 'lost': 'Lost', 'lostHint': 'You vanish on a bender. Play a different character until this one returns.',
 'tapped': 'Tapped', 'tappedHint': 'Your current purveyor cuts you off. Find a new source for your vice.'})
group('DW.Xp', {'label': 'XP', 'playbook': 'Playbook', 'insight': 'Insight', 'prowess': 'Prowess', 'resolve': 'Resolve',
 'desperate': 'Every time you roll a desperate action, mark xp in that action’s attribute.',
 'endNote': 'At the end of each session, for each item below, mark 1 xp (in your playbook or an attribute) or 2 xp if that item occurred multiple times.',
 'endSession': 'End of session', 'sessionTitle': 'End of session: {name}', 'crewTitle': 'End of session: {name}', 'mark': 'Mark xp',
 'sessionHint': 'For each trigger, mark 1 if it happened, 2 if it happened a lot.', 'trackLegend': 'Mark it on', 'total': '{n} xp',
 'marked': '{name} marks {n} xp ({track}).'})
group('DW.Advance', {'kicker': 'Advance', 'title': '{name} takes an advance', 'playbook': 'Choose a new special ability.',
 'attribute': 'Add an action dot under {attr}.', 'crew': '{name} advances', 'crewHint': 'Take a new crew ability, or mark two upgrade boxes.',
 'profits': 'Profits: each scoundrel gets {n} stash.'})
group('DW.Develop', {'kicker': 'Development', 'notFull': 'The rep tracker isn’t full yet.', 'coin': 'Advancing Tier costs {n} coin.',
 'tier': '{name} rises to Tier {tier}', 'hold': '{name}’s hold becomes strong', 'paid': 'Paid {n} coin. Hold is now weak.',
 'advance': 'Develop: advance Tier ({n} coin)', 'strengthen': 'Develop: make hold strong'})
group('DW.Harm', {'label': 'Harm', 'needHelp': 'Need help', 'lessEffect': 'Less effect', 'minusDie': 'Harm', 'fatal': 'Fatal or catastrophic',
 'fatalShort': 'Fatal', 'healing': 'Healing', 'healingHint': 'Tick during downtime recovery. When it fills, each harm drops a level.',
 'needHelpWarn': 'Severe harm: you can’t act unless helped or you push yourself.', 'minusDieNote': 'Moderate harm: -1d (already counted).',
 'lessEffectNote': 'Lesser harm: effect reduced one level.'})
group('DW.Armor', {'armor': 'Armor', 'heavy': 'Heavy', 'special': 'Special', 'uses': 'Armor uses', 'title': 'Use armor', 'use': 'Mark it',
 'explain': 'Mark an armor box to reduce or avoid the consequence without rolling.', 'none': 'No armor left to use.',
 'used': '{name} uses {armor} armor', 'usedHint': 'The consequence is reduced or avoided.'})
group('DW.Stress', {'took': '{name} takes {n} {label}', 'cleared': '{name} clears {n} {label}'})
group('DW.Trauma', {'title': '{name} suffers {label}', 'kicker': '{label}', 'mark': 'Mark the condition',
 'explain': '{name}’s stress track is full. Clear stress, mark a {label} condition, and leave the scene.', 'custom': 'Or write your own',
 'suffered': '{name} becomes {condition}', 'out': 'Out of action for the rest of this scene.',
 'retire': 'That is the last trauma. The character must retire.', 'unnamed': 'Broken', 'outBanner': 'Out of action after trauma.', 'back': 'Back in action'})
group('DW.Resist', {'title': '{name} resists', 'kicker': 'Resistance', 'generic': 'Resisting a consequence', 'consequence': 'Consequence',
 'consequenceHint': 'What are you resisting?', 'attribute': 'Attribute', 'attrHint': 'Insight for deception and understanding; Prowess for physical strain and injury; Resolve for mental strain and willpower.',
 'explain': 'Resistance always works: the consequence is reduced or avoided. You take 6 minus your highest die in {label}.',
 'cost': '{n} {label}', 'critical': 'Critical! Clear 1 {label}', 'outcome': 'The consequence is reduced or avoided.',
 'reason': 'Resistance', 'protecting': 'Protecting {name}', 'hint': 'Resist with {n}d'})
group('DW.Roll', {'roll': 'Roll', 'actionTitle': '{name}: action roll', 'goal': 'Goal', 'goalHint': 'What are you trying to do?', 'action': 'Action',
 'setByGM': 'set by the GM', 'bonusDice': 'Bonus dice', 'assistedBy': 'Assisted by', 'noBonusDie': 'No bonus die',
 'pushDie': 'Push yourself: +1d (2 {label})', 'specialDie': 'Special armor: +1d (push without stress)', 'bargainDie': 'Devil’s Bargain: +1d',
 'bargainHint': 'The bargain (if any)', 'pushEffect': 'Push yourself for +1 effect (2 {label})', 'pushHarm': 'Push yourself to act despite severe harm (2 {label})',
 'otherDice': 'Other dice (+/-)', 'leadGroup': 'Lead a group action', 'poolN': '{n}d', 'poolZero': '0d: roll 2, keep the lowest',
 'costs': 'costs {n} {label}', 'assistCost': 'your helper takes 1 stress', 'traumaWarn': 'This will overflow your stress: {label}!',
 'assist': 'Assist', 'push': 'Pushed', 'special': 'Special armor', 'bargain': 'Devil’s Bargain', 'bonus': 'Bonus',
 'pushEffectNote': 'Pushed for +1 effect.', 'pushHarmNote': 'Pushed to act despite severe harm.', 'bargainNote': 'Devil’s Bargain',
 'assistedBy': 'Assisted by', 'assistPending': '{name} assists: they take 1 stress.', 'assistReason': 'Assisting {name}',
 'pushReason': 'Pushed', 'leading': 'leading a group', 'joining': 'group action', 'zeroNote': 'zero dice: lowest of two',
 'dead': '{name} has suffered fatal harm.', 'noCharacter': 'Assign yourself a scoundrel (User Configuration), or select a scoundrel’s token, to do that.',
 'bonusDie': 'Bonus die', 'bonusDieHint': '<strong>Push yourself</strong> (take 2 {label}) <em>or</em> accept a <strong>Devil’s Bargain</strong>.'})
L['DW']['Roll']['assistedBy'] = 'Assisted by {name}'
L['DW']['Roll']['assistLabel'] = 'Assisted by'
group('DW.Card', {'resist': 'Resist', 'armor': 'Armor', 'protect': 'Protect', 'assistStress': '{name} takes 1 stress', 'joinGroup': 'Join the group',
 'closeGroup': 'Settle the group action', 'rollAction': 'Roll', 'loadout': 'Choose load', 'entanglement': 'Roll entanglements',
 'income': 'Collect claim income', 'bump': 'Spend 1 coin: +1 result'})
group('DW.Group', {'kicker': 'Group action', 'already': 'You’ve already joined this group action.', 'best': 'Best', 'failures': '{n} failed',
 'result': '{name}’s group action', 'participants': 'With: {names}.', 'leaderStress': 'The leader takes {n} {label}, one for each failure.', 'noStress': 'No failures: no stress for the leader.'})
group('DW.Engagement', {'title': 'Engagement roll', 'kicker': 'Engagement', 'button': 'Engagement roll', 'advantages': 'Major advantages', 'disadvantages': 'Major disadvantages',
 'hint': '1d for sheer luck. +1d for each major advantage (a bold plan, a vulnerable target, friends helping), -1d for each major disadvantage (a well-defended target, enemies in the way).',
 'abilitiesHint': 'Add bonus dice for abilities and claims that apply (Predators, Cover Identities, City Records…).',
 'claimBonus': '+1d from a claim for this plan.', 'claimPlans': 'Claims give +1d for',
 'critical': 'Exceptional', 'success': 'Good result', 'partial': 'Mixed result', 'failure': 'Bad result',
 'criticalHint': 'You’ve already overcome the first obstacle and you’re in a controlled position for what’s next.',
 'successHint': 'You’re in a controlled position when the action starts.', 'partialHint': 'You’re in a risky position when the action starts.',
 'failureHint': 'You’re in a desperate position when the action starts.', 'started': 'The score began {position}.'})
group('DW.Flashback', {'title': '{name}: flashback', 'kicker': 'Flashback', 'ok': 'Pay and flash back', 'button': 'Flashback',
 'what': 'What did you do?', 'whatHint': 'Earlier that night…', 'costLabel': '{label} cost (the GM sets it)',
 'cost0': 'an ordinary action with easy opportunity', 'cost1': 'a complex action or unlikely opportunity',
 'cost2': 'an elaborate action with special opportunities or contingencies', 'cost3': 'something truly elaborate',
 'hint': 'If the flashback action is challenging, roll for it as usual.', 'cost': '{n} {label}'})
group('DW.Call', {'title': 'Call for a roll', 'kicker': 'The GM calls for a roll', 'ok': 'Call for it', 'who': 'Who rolls (none = anyone)',
 'playerChoice': 'Player’s choice', 'anyAction': 'Make an action roll', 'anyone': 'Anyone', 'consequence': 'At stake', 'consequenceHint': 'What could go wrong?',
 'goalHint': 'What are they trying to do?'})
group('DW.Score', {'free': 'Free play', 'freeHint': 'Choose a target, gather information, decide on the plan.', 'target': 'Target', 'targetTier': 'Target Tier',
 'type': 'Score type', 'location': 'Location', 'plan': 'The plan', 'after': 'After the score', 'afterHint': 'Payoff, heat, then entanglements, in that order.',
 'log': 'Campaign tracker', 'logEmpty': 'Completed scores appear here.', 'when': 'Date', 'notes': 'Entanglements, faction changes, clocks advanced…'})
group('DW.Crew', {'name': 'Crew name', 'reputation': 'Reputation', 'lair': 'Lair', 'rep': 'Rep', 'turf': 'Turf', 'turfBox': 'Turf: rep you no longer need to develop.',
 'hold': 'Hold', 'tier': 'Tier', 'heat': 'Heat', 'wanted': 'Wanted', 'xp': 'Crew XP', 'members': 'Scoundrels',
 'membersHint': 'Drop a scoundrel here, or choose this crew on their sheet.', 'memberStress': 'Stress',
 'advanceStash': 'Each time the crew advances, each scoundrel gets stash equal to Tier+2.',
 'warHint': 'At war: +1 heat from scores, hold drops by one, and only one free downtime activity.',
 'tierRoll': '{name}: Tier roll', 'tierRollHint': 'Roll the crew’s Tier', 'contacts': 'Contacts', 'contactsHint': 'Mark your favourite contact with the triangle.',
 'favorite': 'Favourite contact', 'huntingGrounds': 'Hunting Grounds', 'huntingArea': 'Where (three or four city blocks)',
 'huntingHint': 'On your hunting grounds, operations of your preferred type get +1d to gather information and a free downtime activity towards them.',
 'lairDistrict': 'Lair district', 'deity': 'Deity', 'deityFeatures': 'Its features', 'deityHint': 'Alluring, Cruel, Ferocious, Monstrous, Radiant, Sinister, Serene, Transcendent',
 'vehicle': 'Vehicle', 'none': 'There is no crew yet. Create a Crew actor.'})
group('DW.CrewType', {'choose': 'Choose a crew type', 'dropHint': 'Drag a crew type here from the Crew Types compendium.',
 'applied': '{name} is now a crew of {type}.', 'dragHint': 'Drag onto a crew sheet to apply it.'})
group('DW.Claims', {'label': 'Claims', 'prison': 'Prison claims', 'offPathTitle': 'Off the path',
 'offPath': '{name} doesn’t connect to anything you hold. Seizing it off the roadmap takes exceptional effort. Mark it anyway?'})
group('DW.Upgrade', {'special': 'Crew upgrades', 'lair': 'Lair', 'training': 'Training', 'quality': 'Quality',
 'costs': 'New cohort: 2 upgrades. Add a type: 2 upgrades.',
 'carriage': 'Carriage', 'boat': 'Boat', 'hidden': 'Hidden', 'quarters': 'Quarters', 'secure': 'Secure', 'vault': 'Vault', 'workshop': 'Workshop', 'vehicle': 'Vehicle',
 'insight': 'Insight', 'prowess': 'Prowess', 'resolve': 'Resolve', 'personal': 'Personal', 'mastery': 'Mastery',
 'documents': 'Documents', 'gear': 'Gear', 'implements': 'Implements', 'supplies': 'Supplies', 'tools': 'Tools', 'weapons': 'Weapons',
 'carriageHint': 'A carriage, two goats to pull it, and a stable. A second upgrade adds armor and larger, swifter goats.',
 'boatHint': 'A boat, a dock on a waterway, and a shack for boating supplies. A second upgrade adds armor and cargo capacity.',
 'hiddenHint': 'Your lair has a secret location and is disguised to hide it from view.',
 'quartersHint': 'Living quarters for the crew. Without them, each PC sleeps elsewhere, and is vulnerable when they do.',
 'secureHint': 'Locks, alarms and traps. A second upgrade adds arcane measures against spirits.',
 'vaultHint': 'Storage for coin rises to 8; a second upgrade raises it to 16. Part of it can serve as a holding cell.',
 'workshopHint': 'Tools for tinkering and alchemy, and a small library: long-term projects without leaving the lair.',
 'vehicleHint': 'Your vehicle. A second upgrade gives it armor.',
 'insightHint': 'Mark 2 xp (not 1) when you train Insight.', 'prowessHint': 'Mark 2 xp (not 1) when you train Prowess.',
 'resolveHint': 'Mark 2 xp (not 1) when you train Resolve.', 'personalHint': 'Mark 2 xp (not 1) when you train your playbook.',
 'masteryHint': 'Action ratings may advance to 4. Costs four upgrade boxes.',
 'documentsHint': '+1 quality for documents.', 'gearHint': '+1 quality for burglary and climbing gear.', 'implementsHint': '+1 quality for arcane implements.',
 'suppliesHint': '+1 quality for subterfuge supplies.', 'toolsHint': '+1 quality for demolition and tinkering tools.', 'weaponsHint': '+1 quality for weapons.'})
group('DW.Hold', {'weak': 'Weak', 'strong': 'Strong'})
group('DW.Coin', {'label': 'Coin'})
group('DW.Stash', {'label': 'Stash', 'poor': 'Poor soul (0-10)', 'meager': 'Meager (11-20)', 'modest': 'Modest (21-39)', 'fine': 'Fine (40)'})
group('DW.Sheet', {'name': 'Name', 'alias': 'Alias', 'look': 'Look', 'crew': 'Crew', 'heritage': 'Heritage', 'heritageHint': 'Family life',
 'background': 'Background', 'backgroundHint': 'Specific history', 'vice': 'Vice', 'purveyor': 'Purveyor', 'more': 'More', 'deleteCohort': 'Dismiss this cohort', 'editCohort': 'Edit this cohort', 'postHint': 'Show in chat',
 'adjustments': 'Adjustments', 'stressBonus': 'Extra {label} boxes', 'traumaBonus': 'Extra {label} boxes', 'retired': 'Retired', 'retiredBanner': 'Retired',
 'ratingCap': 'Action ratings can’t go above {n} yet. The crew’s Mastery upgrade raises the limit to 4.',
 'ratingCapGM': 'Action ratings can’t go above {n} yet: the crew needs the Mastery upgrade. Shift-click to override.',
 'lockedDot': 'Locked until the crew has the Mastery upgrade'})
group('DW.SheetLabel', {'scoundrel': 'Scoundrel', 'crew': 'Crew', 'faction': 'Faction', 'clock': 'Clock', 'item': 'Blades item'})
group('DW.Tab', {'play': 'Playbook', 'gear': 'Load', 'people': 'Friends', 'notes': 'Notes', 'crew': 'Crew', 'upgrades': 'Upgrades & Cohorts',
 'score': 'Score & Downtime', 'contacts': 'Contacts'})
group('DW.Playbook', {'choose': 'Choose a playbook', 'dropHint': 'Drag a playbook here from the Playbooks compendium.',
 'applied': '{name} takes up the {playbook} playbook.', 'dragHint': 'Drag onto a scoundrel to apply it: abilities, items, friends and starting actions.',
 'cutter': 'Cutter', 'hound': 'Hound', 'leech': 'Leech', 'lurk': 'Lurk', 'slide': 'Slide', 'spider': 'Spider', 'whisper': 'Whisper',
 'ghost': 'Ghost', 'hull': 'Hull', 'vampire': 'Vampire'})
group('DW.Spirit', {'label': 'spirit'})
group('DW.Ability', {'label': 'Special abilities', 'traits': 'Traits'})
group('DW.Gear', {'playbook': 'Playbook items', 'standard': 'Standard items', 'add': 'Add an item', 'italicHint': 'Faded items have no load.',
 'toggleHint': 'Tick when you reveal you brought it.'})
group('DW.Friends', {'label': 'Friends', 'hint': 'Mark one close friend (▲) and one rival (▼).', 'friend': 'Close friend', 'rival': 'Rival', 'role': 'Who they are'})
group('DW.Gather', {'label': 'Gather information'})
group('DW.Teamwork', {'label': 'Teamwork', 'assist': 'Assist', 'assistHint': 'a teammate (1 stress).', 'lead': 'Lead', 'leadHint': 'a group action.',
 'protect': 'Protect', 'protectHint': 'a teammate.', 'setup': 'Set up', 'setupHint': 'a teammate.'})
group('DW.Item', {'playbook': 'Playbook', 'max': 'Boxes', 'taken': 'Marked', 'rules': 'Rules', 'category': 'Quality category', 'maxUses': 'Uses',
 'standard': 'Standard item', 'used': 'Carried this score', 'startingActions': 'Starting actions', 'need': 'Need', 'startingUpgrades': 'Starting upgrades'})
group('DW.New', {'gear': 'New item', 'ability': 'New ability', 'cohort': 'New cohort', 'crewAbility': 'New crew ability'})
group('DW.Drop', {'crewOnly': 'That belongs on a crew sheet.', 'scoundrelOnly': 'That belongs on a scoundrel’s sheet.'})
group('DW.Vampire', {'darkTalent': 'Dark Talent attribute (max 5)'})
group('DW.Toolbar', {'collapse': 'Blades in the Dark', 'crew': 'Crew sheet', 'clocks': 'Clocks', 'factions': 'Factions', 'fortune': 'Fortune roll',
 'call': 'Call for a roll', 'rules': 'Rules reference'})
group('DW.Settings.toolbar', {'name': 'Show the Blades toolbar', 'hint': 'A small toolbar under the scene controls with clocks, factions, rolls and rules.'})
group('DW.Settings.clocksOnLoad', {'name': 'Open the clocks panel on load', 'hint': 'Show pinned clocks when the world loads.'})
json.dump(L, open('/home/claude/duskwall/lang/en.json', 'w'), indent=2, ensure_ascii=False)
print('ok')
