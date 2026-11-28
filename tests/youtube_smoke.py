"""Download a live YouTube playlist using the app's downloader, without Yoto."""

import argparse
import tempfile

from app import download_playlist


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url")
    parser.add_argument("expected_tracks", type=int)
    args = parser.parse_args()
    if args.expected_tracks < 1:
        parser.error("expected_tracks must be positive")

    with tempfile.TemporaryDirectory() as workdir:
        title, tracks = download_playlist(args.url, workdir)
        if len(tracks) != args.expected_tracks:
            raise SystemExit(f"{title}: downloaded {len(tracks)}/{args.expected_tracks} tracks")
        for track, path in tracks:
            if not path.is_file() or path.stat().st_size == 0:
                raise SystemExit(f"{title}: missing or empty audio for {track}")
        print(f"{title}: downloaded {len(tracks)} audio files")


if __name__ == "__main__":
    main()
