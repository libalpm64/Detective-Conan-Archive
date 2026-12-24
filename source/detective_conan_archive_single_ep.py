#!/usr/bin/env python3
"""Detective Conan - Single Episode Test"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from detective_conan_archive import (
    process_episode,
    extract_episode,
    DIRS,
    logger
)


def test_episode(ep_num: int) -> bool:
    """Test processing a single episode."""
    logger.info(f"\n{'='*50}\nTesting Episode {ep_num}\n{'='*50}")
    
    for season in sorted(DIRS['shows_dir'].iterdir()):
        if not season.is_dir() or "Season" not in season.name:
            continue
        
        for video in season.glob("*.mkv"):
            if video.name.lower().endswith((".remaster.mkv", ".chaptered.mkv")):
                continue
            if extract_episode(video.name) == ep_num:
                logger.info(f"Found: {video.name}")
                logger.info(f"Location: {season.name}")

                success = process_episode(video, ep_num)
                logger.info(f"\n{'[OK]' if success else '[FAIL]'} Episode {ep_num}")
                return success
    
    logger.error(f"Episode {ep_num} not found")
    return False


def main():
    print("="*50)
    print("Detective Conan - Single Episode Test")
    print("="*50)
    print("\nTest episodes:")
    print("  124 - First Fan + BB subs")
    print("  515 - In-house NFJP subtitles and chapters")
    print("  724 - Fabre/Netflix (Fan + BB from SRT)")
    print("  754 - Erai-raws (keep CR, add fan)")
    
    while True:
        try:
            inp = input("\nEpisode number (q to quit): ").strip()
            if inp.lower() == 'q':
                return
            
            ep = int(inp)
            if not 1 <= ep <= 1132:
                print("Must be 1-1132")
                continue
            break
        except ValueError:
            print("Enter a valid number")
    
    print(f"\nProcessing episode {ep}...\n")
    success = test_episode(ep)
    print(f"\n{'='*50}\n{'Success' if success else 'Failed'}\n{'='*50}")


if __name__ == "__main__":
    main()
