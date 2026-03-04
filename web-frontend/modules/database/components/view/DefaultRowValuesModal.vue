<template>
  <Modal
    ref="modal"
    @hidden="hidden"
  >
    <template #actions>
    </template>
    <template #content>
      <div class="box__title">
        <h2 class="row-modal__title">
          {{ heading }}
        </h2>
      </div>
      <ul v-if="fetched" class="row-modal__field-list margin-bottom-0">
        <li
          v-for="field in defaultValueFields"
          :key="'row-edit-field-' + field.id"
          class="row-modal__field-item"
        >
          <RowEditModalField
            :ref="'field-' + field.id"
            :field="field"
            :can-be-hidden="false"
            :hidden="false"
            :read-only="readOnly"
            :row="row"
            :view="view"
            :table="table"
            :database="database"
            :sortable="false"
            :can-modify-fields="false"
            :all-fields-in-table="allFieldsInTable"
            @update="updateDefaultValues({ field, value: $event.value })"
          ></RowEditModalField>
        </li>
      </ul>
      <div class="actions">
        <Button type="secondary" :disabled="false" :loading="false" @click="hide">
            {{ $t('action.cancel') }}
        </Button>
        <Button type="primary" :disabled="false" :loading="false">
          {{ $t('defaultRowValuesModal.saveChanges') }}
        </Button>
      </div>
    </template>
    <template #sidebar>
    </template>
  </Modal>
</template>

<script>
import modal from '@baserow/modules/core/mixins/modal'
import RowEditModalField from '@baserow/modules/database/components/row/RowEditModalField'
import { notifyIf } from '@baserow/modules/core/utils/error'
import ViewService from '@baserow/modules/database/services/view'

export default {
  name: 'DefaultRowValuesModal',
  components: {
    RowEditModalField,
  },
  mixins: [modal],
  props: {
    database: {
      type: Object,
      required: true,
    },
    table: {
      type: Object,
      required: true,
    },
    view: {
      type: [Object, null],
      required: false,
      default: null,
    },
    allFieldsInTable: {
      type: Array,
      required: true,
    },
    readOnly: {
      type: Boolean,
      required: true,
    },
  },
  emits: [
    'hidden',
  ],
  data() {
    return {
      fetched: false,
      defaultValues: {},
    }
  },
  computed: {
    heading() {
      return this.$t('defaultRowValuesModal.title')
    },
    defaultValueFields() {
      return this.allFieldsInTable.filter((field) => {
        const fieldType = this.$registry.get('field', field.type)
        return fieldType.canSetDefaultViewRowValue()
      })
    },
    row() {
      const remapped = Object.fromEntries(
        this.defaultValueFields.map((field) => {
          const fieldType = this.$registry.get('field', field.type)
          const defaultValue = this.defaultValues[field.id]

          if (defaultValue !== undefined) {
            const convertedValue = fieldType.convertViewDefaultValue(field, defaultValue?.value)
            return [`field_${field.id}`, convertedValue || fieldType.getEmptyValue(field)]
          }

          return [`field_${field.id}`, fieldType.getEmptyValue(field)]
        })
      )
      return remapped
    }
  },
  methods: {
    async show(...args) {
      this.getRootModal().show(...args)
      await this.fetchDefaultValues()
    },
    hidden(...args) {
      this.$emit('hidden')
    },
    async fetchDefaultValues() {
      try {
        const { data } = await ViewService(this.$client).fetchDefaultValues(this.view.id)
        this.defaultValues = data
        this.fetched = true
      } catch (error) {
        notifyIf(error, 'view')
      }
    },
    async updateDefaultValues({ field, value }) {
      const fieldType = this.$registry.get('field', field.type)
      const preparedValue = fieldType.prepareDefaultValue(field, value)
      const values = {[field.id]: { value: preparedValue } }

      try {
        const { data } = await ViewService(this.$client).updateDefaultValues(this.view.id, values)
        this.defaultValues = { ...this.defaultValues, ...data }
      } catch (error) {
        notifyIf(error, 'view')
      }
    },
  },
}
</script>
