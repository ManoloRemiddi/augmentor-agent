# Copyright © 2026 Manolo Remiddi · SPDX-License-Identifier: LicenseRef-Augmentor-MIT-Resale-1.0
"""Launch policy for Augmentor-owned DSH web processes, including recovery."""
from pathlib import Path


def web(root, environment):
    # DSH stops parsing its options at the first web application argument.
    # Always put the overlay before --host, --port and --no-open.
    overlay = Path(root).absolute() / 'services/dsh/privacy.yml'
    if not overlay.is_file():
        raise ValueError('Missing DSH privacy policy. Repair the Augmentor installation.')
    environment.update(DSH_TELEMETRY_DISABLED='1', DSH_TELEMETRY_MODE='DISABLED')
    return ['web', '--patch', str(overlay)]
