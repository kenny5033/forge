<script lang="ts">
	import "$lib/app.css";
	import Card from "$lib/components/Card.svelte";
	import { type PageProps } from "./$types";

  let {data}: PageProps = $props();
</script>

{#snippet content()}
	<ul>
		{#each data.routine.workouts as workout}
			<li>{workout.name} ({workout.type.toLocaleUpperCase()})</li>
		{/each}
	</ul>
{/snippet}

<Card title={data.routine.name} content={content} />


<style>
</style>
