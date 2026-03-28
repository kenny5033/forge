<script lang="ts">
	import "$lib/app.css";
	import { type PageProps } from "./$types";

  let {data}: PageProps = $props();
</script>

<h1>{data.routine.name} ({data.routine.id})</h1>
<ul>
{#each data.routine.workouts as workout }
	<li>{workout.name} ({workout.type.toLocaleUpperCase()})</li>
{/each}
</ul>


<style>
h1 {
	color: var(--forge-orange);
}
</style>
