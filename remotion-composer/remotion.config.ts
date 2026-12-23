import path from 'node:path';
import { Config } from '@remotion/cli/config';

Config.setBrowserExecutable(
  path.resolve(
    process.cwd(),
    'node_modules/.remotion/chrome-headless-shell/win64/chrome-headless-shell-win64/chrome-headless-shell.exe',
  ),
);
