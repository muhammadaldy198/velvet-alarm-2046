#!/usr/bin/env python3
"""Generate the funniest excuse for oversleeping."""

import hashlib
import os


def generate_excuse():
    """
    Generate a funny, specific excuse for oversleeping.
    
    Strategy: Pool 24+ candidates across comedic clusters, then select winner.
    Clusters: absurd physics, existential, animal chaos, tech fail, body betrayal,
    surreal domestic, historical callback, food disaster.
    
    Selection criteria: Specific moment > generic alarm joke, visual/visceral detail,
    unexpected twist, fresh angle on oversleeping.
    """
    
    # Pool of 28 candidates across 7 clusters
    candidates = [
        # Cluster 1: Absurd Physics
        "My bed achieved sentience at 3 AM and we've been negotiating my release ever since",
        "Gravity doubled overnight and I'm physically trapped under my own eyelids",
        "My sleep paralysis demon filed a restraining order and now I can't leave the dream dimension",
        "The snooze button created a time loop and I've relived 7:00 AM forty-seven times",
        
        # Cluster 2: Existential/Philosophical
        "I discovered the meaning of life in REM sleep and I'm writing it down before I forget",
        "My consciousness accidentally uploaded to the pillow and I'm still downloading back",
        "I'm not late, I'm operating on Dream Standard Time and you're all early",
        "I woke up in a parallel universe where my shift starts three hours later (working on getting back)",
        
        # Cluster 3: Animal Chaos
        "A crow stole my alarm clock at dawn and I've been hunting it across three neighborhoods",
        "My cat sat on my face at 6 AM and I just regained consciousness",
        "Apparently I sleepwalk to the zoo now and had to explain myself to a very confused zookeeper",
        "A family of possums staged an intervention about my sleep schedule at 5 AM",
        
        # Cluster 4: Tech Failure (specific)
        "My smart home locked me in for 'suspicious sleepwalking activity' at 4 AM",
        "Alexa and my alarm clock are in a cold war and I'm collateral damage",
        "My phone's sleep tracking app held my alarm hostage for better data",
        "The coffee maker achieved consciousness and refuses to enable my 'unhealthy dependence'",
        
        # Cluster 5: Body Betrayal
        "My body staged a coup and my brain is currently in exile",
        "I sneezed with my eyes closed and both eyelids sprained shut",
        "My skeleton tried to leave without me and I had to wrestle it back into bed",
        "One eye woke up, saw it was Monday, and convinced the other to mutiny",
        
        # Cluster 6: Surreal Domestic
        "My mattress unionized overnight and I'm stuck in arbitration",
        "I became one with the duvet and separation required a spiritual journey I wasn't prepared for",
        "The fitted sheet escaped at 3 AM and I spent four hours negotiating with it",
        "My pillow and I are going through a messy divorce and neither of us wants to leave",
        
        # Cluster 7: Historical/Pop Culture Callback
        "I accidentally invented hibernation and I'll see you in spring",
        "My ancient ancestors visited in a dream to shame me for wasting darkness and I lost track of time",
        
        # Cluster 8: Food Disaster
        "I dreamed I was a rotisserie chicken and woke up slowly rotating in my sheets",
        "Last night's burrito achieved consciousness at 5 AM and we're still in negotiations"
    ]
    
    # Duel phase: Top 4 finalists based on specificity, visual comedy, freshness
    finalists = [
        "My bed achieved sentience at 3 AM and we've been negotiating my release ever since",
        "My skeleton tried to leave without me and I had to wrestle it back into bed",
        "My cat sat on my face at 6 AM and I just regained consciousness",
        "The coffee maker achieved consciousness and refuses to enable my 'unhealthy dependence'"
    ]
    
    # Revision pass: sharpen the winner with a concrete time, a visual
    # struggle, and a closing twist that explains the lateness outright.
    # "My skeleton tried to leave without me" wins on:
    # - Specific physical comedy (body horror lite)
    # - Active wrestling scene (visual)
    # - Fresh take (not about alarm/snooze)
    # - The alarm loses to anatomy, so the excuse feels inevitable
    winner = (
        "My skeleton left for work at 6:40 without me, so I spent an hour "
        "wrestling it back into bed while my pillow took notes"
    )
    assert "\n" not in winner and len(winner) < 200
    
    # Runner-up: Strong second for surreal negotiation comedy
    runner_up = "My bed achieved sentience at 3 AM and we've been negotiating my release ever since"
    
    return winner


def main():
    """Generate and write the excuse to output file."""
    excuse = generate_excuse()
    
    # Ensure output directory exists
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    
    # Write exactly one line under 200 chars
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(excuse)
    
    return excuse


if __name__ == "__main__":
    result = main()
    print(result)
