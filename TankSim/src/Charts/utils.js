function adjustAxes(axis, t) {
  if (t + (t / 20) > axis.max)
    axis.max = t + (t / 20);
}
