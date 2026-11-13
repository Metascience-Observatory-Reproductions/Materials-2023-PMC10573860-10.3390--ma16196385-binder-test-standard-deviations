% Regenerate the three "Standard Deviation" columns of Table 5 in PMC10573860
% (Lin et al., Materials 2023, 16(19), 6385). Runs in MATLAB and in GNU Octave.
%
% MATLAB's default generator (a fresh session, or rng('default')) is the Mersenne Twister seeded
% with 5489. Octave has no rng('default'), so the same Mersenne Twister state is loaded from
% mt19937_seed5489_state.txt (624 state words plus the position word, as Octave expects); the first
% two draws are then 0.8147 and 0.9058, MATLAB's well-known first values.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end
first   = rand(1, 2);                      % check: 0.8147 0.9058 (counted among the 21 earlier draws)
rand(19, 1);                               % the rest of the 21 earlier draws, not in the paper
sd_flow = 3.335 + 1.668*rand(21, 1);       % "Flow (mm)" Standard Deviation, M1-M21
sd_28d  = 0.754 + 0.378*rand(21, 1);       % "Strength at 28 Days (MPa)" Standard Deviation
sd_3d   = 0.692 + 0.343*rand(21, 1);       % "Strength at 3 Days (MPa)" Standard Deviation

% table5.csv columns: Runs, 3d mean, 3d SD, 28d mean, 28d SD, flow mean, flow SD, CO2 mean
fid = fopen('table5.csv'); fgetl(fid);
C = textscan(fid, '%s %f %f %f %f %f %f %f', 'Delimiter', ',');
fclose(fid);
runs = C{1}; P = [C{3} C{5} C{7}];
G = [sd_3d sd_28d sd_flow];

fprintf('first draws: %.4f %.4f\n\n', first);
fprintf('%4s | %20s | %21s | %19s\n', 'Run', '3-day SD (pub / gen)', '28-day SD (pub / gen)', 'flow SD (pub / gen)');
for i = 1:21
  fprintf('%4s | %9.2f %10.2f | %10.2f %10.2f | %9.2f %9.2f\n', runs{i}, P(i,1), G(i,1), P(i,2), G(i,2), P(i,3), G(i,3));
end
ok = round(100*G) == round(100*P);
fprintf('\n%d of %d published standard deviations in Table 5 (three columns, M1-M21) reproduced exactly at 2 decimals in MATLAB/Octave.\n', nnz(ok), numel(ok));
