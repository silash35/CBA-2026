function adjustAxes(axis, t) {
  if (t + 0.1 > axis.max)
    axis.max = t + 0.1;

  if (t > 3)
    axis.min = t - 3;
}
