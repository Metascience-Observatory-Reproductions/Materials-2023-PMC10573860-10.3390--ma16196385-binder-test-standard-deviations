% Regenerate the three 'Standard Deviation' columns of Table 5 (MATLAB or GNU Octave).
% MATLAB's default stream (rng('default')) is the Mersenne Twister seeded with 5489. Octave
% reproduces it after loading the state file next to this script.
% Draws 1-21 are not used by the table; draws 22-42, 43-63 and 64-84 (1-based) are the
% Flow, 28-day and 3-day standard deviations of runs M1..M21 (columns 2-4 of rand(21, 4)).
if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
R = rand(21, 4);
flow_sd = 3.335  + 1.668 * R(:, 2);
sd28    = 0.754  + 0.378 * R(:, 3);
sd3     = 0.692  + 0.343 * R(:, 4);

pub_flow = [3.39 4.75 4.89 4.47 4.60 4.57 3.99 4.43 3.62 4.51 3.39 3.80 3.41 3.50 4.71 4.49 3.86 4.92 3.39 4.07 3.97]';
pub_sd28 = [1.04 1.05 0.82 0.94 0.92 1.00 1.02 1.04 0.86 1.01 1.00 0.82 0.80 0.94 1.12 0.88 0.98 0.84 1.04 0.85 0.95]';
pub_sd3  = [0.93 1.00 1.02 0.88 0.74 0.74 0.78 0.98 0.78 0.97 0.78 1.01 0.81 0.76 0.78 0.90 0.85 0.81 0.98 0.89 0.88]';

k1 = abs(pub_flow - flow_sd) <= 0.005 + 1e-9;
k2 = abs(pub_sd28 - sd28)    <= 0.005 + 1e-9;
k3 = abs(pub_sd3  - sd3)     <= 0.005 + 1e-9;
fprintf('Flow SD: %d of 21\n', nnz(k1));
fprintf('28-day SD: %d of 21\n', nnz(k2));
fprintf('3-day SD: %d of 21\n', nnz(k3));
fprintf('\n%d of 63 claimed values reproduced in MATLAB/Octave.\n', nnz(k1) + nnz(k2) + nnz(k3));
